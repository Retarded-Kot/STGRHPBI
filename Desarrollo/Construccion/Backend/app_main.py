from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from pathlib import Path
from dotenv import load_dotenv
import os
import re
import json
import time
import pyodbc

# --- 2026 Langchain Modern Imports ---
from langchain_classic.chains import create_retrieval_chain
from langchain_classic.chains.combine_documents import create_stuff_documents_chain
from langchain_core.prompts import ChatPromptTemplate
from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_ollama import OllamaLLM
from langchain_core.documents import Document
from groq import Groq

from schema_metadata import schema
from sql_examples import sql_examples

# Load environment variables dynamically
base_dir = Path(__file__).resolve().parent.parent
dotenv_path = base_dir / "Server" / ".env"
load_dotenv(dotenv_path=dotenv_path)

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

SQL_SERVER_CONFIG = {
    "server": os.getenv("DB_SERVER"),
    "database": os.getenv("DB_DATABASE"),
    "username": os.getenv("DB_USER"),
    "password": os.getenv("DB_PASSWORD"),
    "driver": "{ODBC Driver 17 for SQL Server}",
}

class Query(BaseModel):
    prompt: str

def strip_think_tags(text: str) -> str:
    if not text:
        return ""
    cleaned = re.sub(r"<think>.*?</think>", "", text, flags=re.DOTALL)
    if "<think>" in cleaned:
        cleaned = cleaned.split("<think>")[0]
    return cleaned.strip()

# --- Schema Context Builders (Esquema estrella completo y compacto) ---
def build_schema_context(user_query: str = "") -> str:
    lines = []
    for table, info in schema.items():
        source = info.get("source_system", "dbo")
        cols = ", ".join(info["columns"].keys())
        lines.append(f"{source}.{table}: {cols}")
    return "\n".join(lines)

def build_detailed_schema_context(user_query: str = "") -> str:
    lines = []
    for table, info in schema.items():
        source = info.get("source_system", "dbo")
        fq_table = f"{source}.{table}"
        if table.startswith("FACT_"):
            cols_desc = "; ".join(
                f"{col} ({cinfo['type']}): {cinfo['description']}"
                for col, cinfo in info["columns"].items()
                if not col.endswith("_Key")
            )
            joins_desc = ", ".join(f"{k}={v}" for k, v in info.get("joins", {}).items())
            lines.append(f"- {fq_table} [{info['description']}] -> Métricas/Atributos: {cols_desc} | Joins: {joins_desc}")
        else:
            cols = ", ".join(info["columns"].keys())
            extra = " (usar MAX(POBLACION_DEPARTAMENTO) por DEPARTAMENTO)" if table == "DIM_UBIGEO" else ""
            lines.append(f"- {fq_table}: {cols}{extra}")
    return "\n".join(lines)

# --- SQL Safety ---
def is_safe_sql(sql: str) -> bool:
    sql_clean = sql.strip().lower()
    return bool(re.match(r"^(select|with)\b", sql_clean)) and not re.search(
        r"\b(update|delete|insert|drop|alter|truncate|create|exec|execute)\b", sql_clean
    )

# --- LLM Setup ---
llm_sql = OllamaLLM(
    model="deepseek-r1:8b",
    temperature=0,
    num_predict=1536,
)

llm_rag = OllamaLLM(
    model="deepseek-r1:8b",
    temperature=0,
    num_predict=1536,
)

# Recarga explícita del .env para tomar la nueva GROQ_API_KEY sin caché de consola
load_dotenv(dotenv_path=dotenv_path, override=True)
groq_api_key = os.getenv("GROQ_API_KEY")
groq_client = Groq(api_key=groq_api_key)

# Modelos vigentes en GroqCloud (Diciembre 2026) con cuota independiente de 200K TPD cada uno
GROQ_MODELS = [
    "openai/gpt-oss-120b",
    "qwen/qwen3.8-27b",
    "openai/gpt-oss-20b",
]
current_groq_idx = 0

# --- SQL Generator: DeepSeek + Groq Semantic & Schema Validator ---
def generate_sql_query(natural_language_query: str, return_raw=False):
    global current_groq_idx
    schema_description = build_schema_context(natural_language_query)
    full_schema_description = build_detailed_schema_context(natural_language_query)
    examples_text = "\n\n".join(
        f"Pregunta: {ex['question']}\nSQL:\n{ex['query'].strip()}"
        for ex in sql_examples
    )

    ds_prompt = f"""
Convierte la siguiente pregunta en lenguaje natural a una consulta T-SQL válida para SQL Server.
- Devuelve SOLO la sentencia SQL sin explicaciones ni bloques markdown.
- Usa nombres completos esquema.tabla (Gastos.FACT_GASTOS, Enapres.FACT_ENAPRES, Atm.FACT_ATM, Generico.DIM_FECHA, Generico.DIM_UBIGEO).
- Encierra entre corchetes las columnas que inician con número: [129G], [129B], [130Z], [130ZA], [130ZB2], [142A].

Esquema:
{schema_description}

Ejemplos:
{examples_text}

Pregunta: {natural_language_query}
SQL:
""".strip()

    try:
        raw_response = llm_sql.invoke(ds_prompt)
        raw_sql = strip_think_tags(raw_response)
    except Exception:
        raw_sql = ""

    groq_prompt = f"""
Valida y corrige el borrador SQL frente a la pregunta del usuario usando T-SQL para SQL Server.
REGLAS:
1. Devuelve SOLO un objeto JSON válido con la clave "sql".
2. Si el usuario pide modificar/borrar datos (UPDATE, DELETE, INSERT, DROP), conserva esa instrucción para que actúe el filtro de seguridad.
3. ABSTENCIÓN: Si preguntan por variables inexistentes en el esquema (cloro residual, pH, turbidez, sensores IoT, coliformes) o años futuros (>= 2027), devuelve exactamente: {{"sql": "ABSTENCION_FUERA_DE_DOMINIO"}}.
4. Usa SIEMPRE TOP N (nunca LIMIT), corchetes en columnas numéricas ([129G], [129B], [130Z], [130ZA], [130ZB2], [142A]), Generico.DIM_FECHA.ANIO como texto ('2023'), MAX(POBLACION_DEPARTAMENTO) al agrupar por DEPARTAMENTO, y multiplicación por 100.0 con NULLIF en porcentajes de eficacia PIA/PIM.
5. Usa nombres completos esquema.tabla según el esquema.

Pregunta del usuario: {natural_language_query}
Borrador SQL: {raw_sql}

Esquema:
{full_schema_description}
""".strip()

    last_err = None
    tpm_waits = 0

    while current_groq_idx < len(GROQ_MODELS):
        model_to_use = GROQ_MODELS[current_groq_idx]
        try:
            response = groq_client.chat.completions.create(
                model=model_to_use,
                temperature=0,
                max_completion_tokens=1024,
                messages=[{"role": "user", "content": groq_prompt}],
                response_format={"type": "json_object"},
            )
            # Pausa preventiva suave para mantenernos dentro de los 8,000 TPM del plan gratuito
            if os.getenv("RUNNING_TESTS") != "1":
                time.sleep(2.5)

            parsed_json = json.loads(response.choices[0].message.content)
            final_sql = parsed_json.get("sql", "").strip()
            return (final_sql, raw_sql) if return_raw else final_sql

        except Exception as e:
            last_err = e
            err_str = str(e).lower()

            # Caso 1: Límite diario agotado (TPD / RPD) -> saltar al siguiente modelo con 200K TPD libres
            if any(k in err_str for k in ["tokens per day", "tpd", "requests per day", "rpd"]):
                current_groq_idx += 1
                tpm_waits = 0
                continue

            # Caso 2: Límite por minuto (8K TPM / 30 RPM) -> leer header 'retry-after' y esperar en silencio
            if ("429" in err_str or "rate_limit" in err_str) and tpm_waits < 8:
                tpm_waits += 1
                retry_sec = 12.0
                if hasattr(e, "response") and e.response is not None:
                    hdr = e.response.headers.get("retry-after")
                    if hdr:
                        try:
                            retry_sec = float(hdr) + 1.5
                        except ValueError:
                            pass
                time.sleep(retry_sec)
                continue

            # Caso 3: Modelo deprecado o error de formato -> pasar al siguiente modelo
            current_groq_idx += 1
            tpm_waits = 0

    raise RuntimeError(f" Cuota o conexión Groq agotada en todos los modelos activos: {last_err}")

# --- SQL Execution ---
def execute_sql_query(query: str):
    conn_str = (
        f"DRIVER={SQL_SERVER_CONFIG['driver']};"
        f"SERVER={SQL_SERVER_CONFIG['server']};"
        f"DATABASE={SQL_SERVER_CONFIG['database']};"
        f"UID={SQL_SERVER_CONFIG['username']};"
        f"PWD={SQL_SERVER_CONFIG['password']}"
    )
    with pyodbc.connect(conn_str) as conn:
        cursor = conn.cursor()
        cursor.execute(query)
        columns = [desc[0] for desc in cursor.description]
        rows = cursor.fetchall()
        return [dict(zip(columns, row)) for row in rows]

# --- RAG Setup ---
def fetch_data_from_sql():
    conn_str = (
        f"DRIVER={SQL_SERVER_CONFIG['driver']};"
        f"SERVER={SQL_SERVER_CONFIG['server']};"
        f"DATABASE={SQL_SERVER_CONFIG['database']};"
        f"UID={SQL_SERVER_CONFIG['username']};"
        f"PWD={SQL_SERVER_CONFIG['password']}"
    )
    queries = {
        "ATM_Contexto": """
            SELECT DISTINCT 
                ANIO, DEPARTAMENTO, PROVINCIA, ATM, ALCALDE, UNIDAD_ORGANICA 
            FROM [dbo].[Vista_ATM_Completa] 
            WHERE UNIDAD_ORGANICA IS NOT NULL 
              AND UNIDAD_ORGANICA NOT IN ('sin datos', 'NO INDICA')
        """,
        "Gastos_Proyectos": """
            SELECT DISTINCT 
                ANIO, DEPARTAMENTO, PROVINCIA, DISTRITO, 
                EJECUTORA_NOMBRE, 
                PRODUCTO_PROYECTO_NOMBRE, 
                ACTIVIDAD_ACCION_OBRA_NOMBRE, 
                META_NOMBRE 
            FROM [dbo].[Vista_Gastos_Completa] 
            WHERE PRODUCTO_PROYECTO_NOMBRE != 'SIN PRODUCTO'
              AND PRODUCTO_PROYECTO_NOMBRE IS NOT NULL
        """
    }
    documents = []
    with pyodbc.connect(conn_str) as conn:
        cursor = conn.cursor()
        for name, sql in queries.items():
            print(f">>> Cargando datos de: {name}")
            cursor.execute(sql)
            cols = [col[0] for col in cursor.description]
            for row in cursor.fetchall():
                row_dict = dict(zip(cols, row))
                semantic_text = ", ".join([f"{k}: {v}" for k, v in row_dict.items() if v is not None])
                documents.append(Document(page_content=semantic_text, metadata={"source": name}))
    return documents

def setup_vectorstore(documents, persist_directory="chroma_db"):
    embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
    persist_path = Path(persist_directory)
    if persist_path.exists() and not documents:
        print(">>> Cargando vectorstore existente")
        return Chroma(persist_directory=persist_directory, embedding_function=embeddings)
    print(">>> Creando nuevo vectorstore")
    return Chroma.from_documents(documents, embeddings, persist_directory=persist_directory)

def create_rag_pipeline(vectorstore):
    retriever = vectorstore.as_retriever(search_kwargs={"k": 8})
    prompt_template = ChatPromptTemplate.from_template(
        "Eres un asistente técnico de gestión de recursos hídricos en el Perú.\n"
        "REGLAS ESTRICTAS DE FIDELIDAD:\n"
        "1. Responde ÚNICAMENTE utilizando los datos presentes en el Contexto recuperado.\n"
        "2. Si el Contexto no contiene información sobre la entidad, variable o año consultado, "
        "responde exactamente: 'No se dispone de información suficiente en los registros consultados para responder esta consulta.'\n"
        "3. No inventes nombres de alcaldes, unidades orgánicas, entidades ejecutoras, proyectos ni fechas.\n\n"
        "Contexto:\n{context}\n\n"
        "Pregunta: {input}\n\n"
        "Respuesta:"
    )
    combine_docs_chain = create_stuff_documents_chain(llm_rag, prompt_template)
    return create_retrieval_chain(retriever, combine_docs_chain)

rag_pipeline = None
VECTORSTORE_PATH = str(Path(__file__).resolve().parent / "chroma_db")

def initialize_rag_pipeline():
    global rag_pipeline
    if not Path(VECTORSTORE_PATH).exists():
        docs = fetch_data_from_sql()
        vectorstore = setup_vectorstore(docs, persist_directory=VECTORSTORE_PATH)
    else:
        vectorstore = setup_vectorstore([], persist_directory=VECTORSTORE_PATH)
    rag_pipeline = create_rag_pipeline(vectorstore)

if __name__ == "__main__" or os.getenv("RUNNING_TESTS") != "1":
    initialize_rag_pipeline()

# --- Endpoints ---
@app.post("/ask")
async def chat_endpoint(query: Query):
    try:
        result = rag_pipeline.invoke({"input": query.prompt})
        if isinstance(result, dict):
            raw_ans = result.get("answer") or result.get("result") or ""
        else:
            raw_ans = str(result)
        response_text = strip_think_tags(raw_ans)
        return {"response": response_text}
    except Exception as e:
        return {"error": f"Error procesando consulta RAG: {str(e)}"}

@app.post("/query")
async def sql_query_endpoint(query: Query):
    try:
        sql, raw_sql = generate_sql_query(query.prompt, return_raw=True)

        if sql.upper().startswith("ABSTENCION"):
            return {
                "error": "Consulta fuera de alcance: la variable o periodo solicitado no se registra en el Data Warehouse.",
                "abstention": True,
                "sql": None,
                "raw_sql": raw_sql
            }

        if re.search(r"<[A-Za-z_][A-Za-z0-9_]*>", sql):
            return {
                "error": "La consulta generada contiene placeholders sin resolver. Reformula la pregunta.",
                "sql": sql,
                "raw_sql": raw_sql
            }

        sql = re.sub(
            r"(?i)\b([A-Za-z0-9_]+\.)?ANIO\s*=\s*(\d{4})",
            lambda m: (m.group(1) or "") + "ANIO = '" + m.group(2) + "'",
            sql
        )

        if not is_safe_sql(sql):
            return {
                "error": "Consulta bloqueada por seguridad. Solo se permiten sentencias de lectura SELECT.",
                "sql": sql,
                "raw_sql": raw_sql
            }

        try:
            results = execute_sql_query(sql)
        except Exception as db_error:
            return {
                "error": f"Error ejecutando SQL: {str(db_error)}",
                "sql": sql,
                "raw_sql": raw_sql
            }

        return {
            "sql": sql,
            "raw_sql": raw_sql,
            "results": results[:10],
            "all_results": results
        }

    except Exception as e:
        return {
            "error": f"Error generando o ejecutando SQL: {str(e)}",
            "sql": None,
            "raw_sql": None
        }