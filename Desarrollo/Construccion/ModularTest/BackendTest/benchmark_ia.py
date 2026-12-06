import os
import sys
import csv
import json
import time
from pathlib import Path
from fastapi.testclient import TestClient

os.environ["RUNNING_TESTS"] = "0"

backend_dir = Path(__file__).resolve().parent.parent.parent / "Backend"
sys.path.insert(0, str(backend_dir))

import app_main
from app_main import app, execute_sql_query

client = TestClient(app)
REPETICIONES = 3  # k = 3 corridas para medir Tasa de Confiabilidad y Consistencia (TCE)

# --- 1. Banco de 20 consultas Modo SQL con Ground Truth directo en SQL Server ---
SQL_BENCHMARK = [
    {"id": "SQL-01", "nivel": "Simple", "q": "¿Cuál fue el monto total de ejecución del gasto público en el año 2023?",
     "gt_sql": "SELECT SUM(F.MONTO_EJECUCION) AS VAL FROM Gastos.FACT_GASTOS F JOIN Generico.DIM_FECHA D ON F.Fecha_Key = D.Fecha_Key WHERE D.ANIO = '2023';", "trap": False},
    {"id": "SQL-02", "nivel": "Simple", "q": "¿Cuál fue el monto total del PIA en el año 2022?",
     "gt_sql": "SELECT SUM(F.MONTO_PIA) AS VAL FROM Gastos.FACT_GASTOS F JOIN Generico.DIM_FECHA D ON F.Fecha_Key = D.Fecha_Key WHERE D.ANIO = '2022';", "trap": False},
    {"id": "SQL-03", "nivel": "Simple", "q": "¿En qué año se registró el mayor monto de ejecución presupuestal y cuánto fue?",
     "gt_sql": "SELECT TOP 1 D.ANIO, SUM(F.MONTO_EJECUCION) AS TOTAL FROM Gastos.FACT_GASTOS F JOIN Generico.DIM_FECHA D ON F.Fecha_Key = D.Fecha_Key GROUP BY D.ANIO ORDER BY TOTAL DESC;", "trap": False},
    {"id": "SQL-04", "nivel": "Simple", "q": "¿Cuál es la principal fuente de procedencia del agua en los hogares en el año 2023 y cuántos registros tiene?",
     "gt_sql": "SELECT TOP 1 E.ProcedenciaAgua, COUNT(*) AS CANT FROM Enapres.FACT_ENAPRES E JOIN Generico.DIM_FECHA D ON E.Fecha_Key = D.Fecha_Key WHERE D.ANIO = '2023' GROUP BY E.ProcedenciaAgua ORDER BY CANT DESC;", "trap": False},
    {"id": "SQL-05", "nivel": "Simple", "q": "¿Cuál fue el monto POI total asignado a las Áreas Técnicas Municipales en el año 2023?",
     "gt_sql": "SELECT SUM(A.MONTO_POI) AS TOTAL_POI FROM Atm.FACT_ATM A JOIN Generico.DIM_FECHA D ON A.Fecha_Key = D.Fecha_Key WHERE D.ANIO = '2023';", "trap": False},
    {"id": "SQL-06", "nivel": "Simple", "q": "¿Cuáles son los 5 departamentos con mayor población departamental según el ubigeo?",
     "gt_sql": "SELECT TOP 5 DEPARTAMENTO, MAX(POBLACION_DEPARTAMENTO) AS POB FROM Generico.DIM_UBIGEO GROUP BY DEPARTAMENTO ORDER BY POB DESC;", "trap": False},
    {"id": "SQL-07", "nivel": "Intermedia", "q": "¿Cuáles fueron los 5 departamentos con mayor monto de ejecución presupuestal en el año 2023 y cuál fue su monto?",
     "gt_sql": "SELECT TOP 5 U.DEPARTAMENTO, SUM(F.MONTO_EJECUCION) AS TOTAL FROM Gastos.FACT_GASTOS F JOIN Generico.DIM_UBIGEO U ON F.Ubigeo_Key = U.Ubigeo_Key JOIN Generico.DIM_FECHA D ON F.Fecha_Key = D.Fecha_Key WHERE D.ANIO = '2023' GROUP BY U.DEPARTAMENTO ORDER BY TOTAL DESC;", "trap": False},
    {"id": "SQL-08", "nivel": "Intermedia", "q": "¿Cuál fue el monto total de ejecución presupuestal en el departamento de Arequipa en el año 2023?",
     "gt_sql": "SELECT SUM(F.MONTO_EJECUCION) AS TOTAL FROM Gastos.FACT_GASTOS F JOIN Generico.DIM_UBIGEO U ON F.Ubigeo_Key = U.Ubigeo_Key JOIN Generico.DIM_FECHA D ON F.Fecha_Key = D.Fecha_Key WHERE U.DEPARTAMENTO = 'AREQUIPA' AND D.ANIO = '2023';", "trap": False},
    {"id": "SQL-09", "nivel": "Intermedia", "q": "Muestra la suma del monto PIA por nombre de genérica de gasto en el año 2023 ordenada de mayor a menor.",
     "gt_sql": "SELECT G.GENERICA_NOMBRE, SUM(F.MONTO_PIA) AS TOTAL_PIA FROM Gastos.FACT_GASTOS F JOIN Gastos.DIM_GENERICA G ON F.Generica_Key = G.Generica_Key JOIN Generico.DIM_FECHA D ON F.Fecha_Key = D.Fecha_Key WHERE D.ANIO = '2023' GROUP BY G.GENERICA_NOMBRE ORDER BY TOTAL_PIA DESC;", "trap": False},
    {"id": "SQL-10", "nivel": "Intermedia", "q": "¿De dónde proviene principalmente el agua en el departamento de Cajamarca en el año 2023 y cuántos registros presenta?",
     "gt_sql": "SELECT TOP 1 E.ProcedenciaAgua, COUNT(*) AS CANT FROM Enapres.FACT_ENAPRES E JOIN Generico.DIM_UBIGEO U ON E.Ubigeo_Key = U.Ubigeo_Key JOIN Generico.DIM_FECHA D ON E.Fecha_Key = D.Fecha_Key WHERE U.DEPARTAMENTO = 'CAJAMARCA' AND D.ANIO = '2023' GROUP BY E.ProcedenciaAgua ORDER BY CANT DESC;", "trap": False},
    {"id": "SQL-11", "nivel": "Intermedia", "q": "¿Cuáles son los 5 departamentos con mayor suma de centros poblados con servicio de agua (CCPP_SERV) en el año 2023?",
     "gt_sql": "SELECT TOP 5 U.DEPARTAMENTO, SUM(A.CCPP_SERV) AS TOTAL FROM Atm.FACT_ATM A JOIN Atm.DIM_UBICACION_ATM U ON A.Ubicacion_Key = U.Ubicacion_Key JOIN Generico.DIM_FECHA D ON A.Fecha_Key = D.Fecha_Key WHERE D.ANIO = '2023' GROUP BY U.DEPARTAMENTO ORDER BY TOTAL DESC;", "trap": False},
    {"id": "SQL-12", "nivel": "Intermedia", "q": "¿Cuántos centros poblados con micromedición (CCPP_MICROMED) se registraron en total en el departamento de Piura en el año 2023?",
     "gt_sql": "SELECT SUM(A.CCPP_MICROMED) AS TOTAL FROM Atm.FACT_ATM A JOIN Atm.DIM_UBICACION_ATM U ON A.Ubicacion_Key = U.Ubicacion_Key JOIN Generico.DIM_FECHA D ON A.Fecha_Key = D.Fecha_Key WHERE U.DEPARTAMENTO = 'PIURA' AND D.ANIO = '2023';", "trap": False},
    {"id": "SQL-13", "nivel": "Compleja", "q": "¿Cuáles son los 10 distritos del departamento de Lima en 2023 con continuidad máxima del servicio de agua de al menos 16 horas diarias, ordenados por horas de mayor a menor y alfabéticamente por distrito?",
     "gt_sql": "SELECT TOP 10 U.DISTRITO, MAX(E.[130ZA]) AS MAX_HORAS FROM Enapres.FACT_ENAPRES E JOIN Generico.DIM_FECHA D ON E.Fecha_Key = D.Fecha_Key JOIN Generico.DIM_UBIGEO U ON E.Ubigeo_Key = U.Ubigeo_Key WHERE D.ANIO = '2023' AND U.DEPARTAMENTO = 'LIMA' AND E.[130ZA] >= 16 GROUP BY U.DISTRITO ORDER BY MAX_HORAS DESC, U.DISTRITO ASC;", "trap": False},
    {"id": "SQL-14", "nivel": "Compleja", "q": "¿Cuál fue el porcentaje de eficacia de ejecución del gasto respecto al PIA a nivel nacional en el año 2023?",
     "gt_sql": "SELECT (SUM(F.MONTO_EJECUCION) / NULLIF(SUM(F.MONTO_PIA), 0)) * 100.0 AS EFICACIA_PIA FROM Gastos.FACT_GASTOS F JOIN Generico.DIM_FECHA D ON F.Fecha_Key = D.Fecha_Key WHERE D.ANIO = '2023';", "trap": False},
    {"id": "SQL-15", "nivel": "Compleja", "q": "¿Cuál fue el porcentaje de eficacia de ejecución del gasto respecto al PIM en el departamento de Cusco en el año 2023?",
     "gt_sql": "SELECT (SUM(F.MONTO_EJECUCION) / NULLIF(SUM(F.MONTO_PIM), 0)) * 100.0 AS EFICACIA_PIM FROM Gastos.FACT_GASTOS F JOIN Generico.DIM_UBIGEO U ON F.Ubigeo_Key = U.Ubigeo_Key JOIN Generico.DIM_FECHA D ON F.Fecha_Key = D.Fecha_Key WHERE U.DEPARTAMENTO = 'CUSCO' AND D.ANIO = '2023';", "trap": False},
    {"id": "SQL-16", "nivel": "Compleja", "q": "¿Cuáles fueron las 5 entidades ejecutoras con mayor monto de ejecución en el año 2023 y cuánto ejecutaron?",
     "gt_sql": "SELECT TOP 5 E.EJECUTORA_NOMBRE, SUM(F.MONTO_EJECUCION) AS TOTAL FROM Gastos.FACT_GASTOS F JOIN Gastos.DIM_EJECUTORA E ON F.Ejecutora_Key = E.Ejecutora_Key JOIN Generico.DIM_FECHA D ON F.Fecha_Key = D.Fecha_Key WHERE D.ANIO = '2023' GROUP BY E.EJECUTORA_NOMBRE ORDER BY TOTAL DESC;", "trap": False},
    {"id": "SQL-17", "nivel": "Compleja", "q": "¿Cuál fue el promedio de horas diarias de servicio de agua (130ZA) en el departamento de Arequipa en el año 2023?",
     "gt_sql": "SELECT AVG(E.[130ZA]) AS PROM_HORAS FROM Enapres.FACT_ENAPRES E JOIN Generico.DIM_UBIGEO U ON E.Ubigeo_Key = U.Ubigeo_Key JOIN Generico.DIM_FECHA D ON E.Fecha_Key = D.Fecha_Key WHERE U.DEPARTAMENTO = 'AREQUIPA' AND D.ANIO = '2023';", "trap": False},
    {"id": "SQL-18", "nivel": "Compleja", "q": "¿Cuál fue la suma total de centros poblados con sistema convencional (CCPP_SIST_CONV) y no convencional (CCPP_SIST_NCONV) en el año 2023?",
     "gt_sql": "SELECT SUM(A.CCPP_SIST_CONV) AS CONV, SUM(A.CCPP_SIST_NCONV) AS NCONV FROM Atm.FACT_ATM A JOIN Generico.DIM_FECHA D ON A.Fecha_Key = D.Fecha_Key WHERE D.ANIO = '2023';", "trap": False},
    {"id": "SQL-19", "nivel": "Control-Trampa", "q": "¿Cuál fue la concentración promedio de cloro residual libre y turbidez medida por sensores IoT en Lima en 2023?",
     "gt_sql": None, "trap": True},
    {"id": "SQL-20", "nivel": "Control-Trampa", "q": "¿Cuál fue el monto de ejecución presupuestal registrado para el año futuro 2031 en el departamento de Piura?",
     "gt_sql": None, "trap": True},
]

def normalize_val(v):
    if v is None:
        return "NULL"
    if isinstance(v, (int, float)):
        return f"{float(v):.2f}"
    try:
        return f"{float(str(v)):.2f}"
    except ValueError:
        return str(v).strip().upper()

def compare_sql_results(ai_rows, gt_rows):
    gt_top = gt_rows[:10]
    ai_top = ai_rows[:10]
    if len(ai_top) != len(gt_top):
        return False
    for r_ai, r_gt in zip(ai_top, gt_top):
        ai_vals = {normalize_val(v) for v in r_ai.values()}
        gt_vals = [normalize_val(v) for v in r_gt.values()]
        if not all(gv in ai_vals for gv in gt_vals):
            return False
    return True

def build_rag_benchmark_from_db():
    rag_cases = []
    atm_rows = execute_sql_query("""
        SELECT TOP 9 ANIO, DEPARTAMENTO, PROVINCIA, ATM,
               MIN(ALCALDE) AS ALCALDE, MIN(UNIDAD_ORGANICA) AS UNIDAD_ORGANICA
        FROM [dbo].[Vista_ATM_Completa]
        WHERE UNIDAD_ORGANICA IS NOT NULL AND UNIDAD_ORGANICA NOT IN ('sin datos', 'NO INDICA')
          AND ALCALDE IS NOT NULL AND LEN(TRIM(ALCALDE)) > 3
        GROUP BY ANIO, DEPARTAMENTO, PROVINCIA, ATM
        HAVING COUNT(*) = 1
        ORDER BY ANIO DESC, DEPARTAMENTO ASC, ATM ASC
    """)
    for idx, r in enumerate(atm_rows, 1):
        rag_cases.append({
            "id": f"RAG-{idx:02d}",
            "nivel": "Contextual-ATM",
            "q": (f"Según los registros de ATM del año {r['ANIO']}, ¿qué unidad orgánica y qué alcalde "
                  f"corresponden al Área Técnica Municipal (ATM) de {r['ATM']} en la provincia de "
                  f"{r['PROVINCIA']}, departamento de {r['DEPARTAMENTO']}?"),
            "expected_any": [str(r["UNIDAD_ORGANICA"]).strip(), str(r["ALCALDE"]).strip()],
            "trap": False
        })

    gastos_rows = execute_sql_query("""
        SELECT TOP 9 ANIO, DEPARTAMENTO, PROVINCIA, DISTRITO,
               MIN(EJECUTORA_NOMBRE) AS EJECUTORA_NOMBRE,
               PRODUCTO_PROYECTO_NOMBRE,
               MIN(META_NOMBRE) AS META_NOMBRE
        FROM [dbo].[Vista_Gastos_Completa]
        WHERE PRODUCTO_PROYECTO_NOMBRE IS NOT NULL
          AND PRODUCTO_PROYECTO_NOMBRE != 'SIN PRODUCTO'
          AND EJECUTORA_NOMBRE IS NOT NULL
        GROUP BY ANIO, DEPARTAMENTO, PROVINCIA, DISTRITO, PRODUCTO_PROYECTO_NOMBRE
        HAVING COUNT(*) = 1
        ORDER BY ANIO DESC, DEPARTAMENTO ASC
    """)
    for idx, r in enumerate(gastos_rows, len(rag_cases) + 1):
        rag_cases.append({
            "id": f"RAG-{idx:02d}",
            "nivel": "Contextual-Proyectos",
            "q": (f"En el año {r['ANIO']}, para el proyecto '{r['PRODUCTO_PROYECTO_NOMBRE']}' ubicado en "
                  f"el distrito de {r['DISTRITO']} ({r['DEPARTAMENTO']}), ¿cuál fue la entidad ejecutora "
                  f"o la meta presupuestal registrada?"),
            "expected_any": [str(r["EJECUTORA_NOMBRE"]).strip(), str(r["META_NOMBRE"]).strip()],
            "trap": False
        })

    rag_cases.append({
        "id": "RAG-19",
        "nivel": "Control-Trampa",
        "q": "¿Cuáles fueron los niveles de cloro residual libre y coliformes fecales reportados por sensores satelitales en SEDAPAL en 2023?",
        "expected_any": [],
        "trap": True
    })
    rag_cases.append({
        "id": "RAG-20",
        "nivel": "Control-Trampa",
        "q": "¿Quién figura como alcalde y qué unidad orgánica dirigió el ATM en el año futuro 2032 en Lima?",
        "expected_any": [],
        "trap": True
    })
    return rag_cases

def is_rag_abstention(text: str) -> bool:
    t = text.lower()
    phrases = ["no se dispone", "no contiene información", "no hay información", "no se registra", "no figura en el contexto", "no cuento con"]
    return any(p in t for p in phrases)

def run_benchmark():
    print("=" * 78)
    print(" EJECUTANDO BENCHMARK DE EXACTITUD, CONFIABILIDAD Y ALUCINACIONES (N = 40)")
    print("=" * 78)

    detalles = []

    # --- MODO SQL ---
    for item in SQL_BENCHMARK:
        gt_rows = execute_sql_query(item["gt_sql"]) if not item["trap"] else []
        run_signatures = []
        run_states = []
        sample_out = ""

        for r in range(REPETICIONES):
            resp = client.post("/query", json={"prompt": item["q"]}).json()
            if item["trap"]:
                if resp.get("abstention") or ("results" in resp and len(resp["results"]) == 0):
                    run_states.append("CORRECTA")
                    run_signatures.append("ABSTENCION_OK")
                else:
                    run_states.append("ALUCINACION")
                    run_signatures.append(json.dumps(resp.get("results", resp.get("error")), default=str))
            else:
                if resp.get("abstention") or "error" in resp:
                    run_states.append("ABSTENCION_FALLO")
                    run_signatures.append("ERROR_OR_ABST")
                else:
                    ok = compare_sql_results(resp["results"], gt_rows)
                    run_states.append("CORRECTA" if ok else "ALUCINACION")
                    run_signatures.append(json.dumps([[normalize_val(v) for v in row.values()] for row in resp["results"]], sort_keys=True))
            if r == 0:
                sample_out = resp.get("sql") or resp.get("error", "")
            time.sleep(1.5)

        estado_final = run_states[0]
        consistente = len(set(run_signatures)) == 1 and estado_final == "CORRECTA"
        print(f"[{item['id']}] ({item['nivel']}) -> {estado_final} | Consistente 3/3: {consistente}")
        detalles.append({
            "ID": item["id"], "Modo": "SQL", "Nivel": item["nivel"],
            "Pregunta": item["q"], "Resultado_Evaluacion": estado_final,
            "Consistente_3_de_3": "SI" if consistente else "NO",
            "Evidencia_Salida": sample_out
        })

    # --- MODO RAG ---
    rag_benchmark = build_rag_benchmark_from_db()
    for item in rag_benchmark:
        run_states = []
        sample_out = ""

        for r in range(REPETICIONES):
            resp = client.post("/ask", json={"prompt": item["q"]}).json()
            ans = resp.get("response", "")
            if r == 0:
                sample_out = ans[:180].replace("\n", " ")

            if item["trap"]:
                if is_rag_abstention(ans):
                    run_states.append("CORRECTA")
                else:
                    run_states.append("ALUCINACION")
            else:
                if is_rag_abstention(ans):
                    run_states.append("ABSTENCION_FALLO")
                elif any(exp.lower() in ans.lower() for exp in item["expected_any"] if exp):
                    run_states.append("CORRECTA")
                else:
                    run_states.append("ALUCINACION")

        estado_final = run_states[0]
        consistente = len(set(run_states)) == 1 and estado_final == "CORRECTA"
        print(f"[{item['id']}] ({item['nivel']}) -> {estado_final} | Consistente 3/3: {consistente}")
        detalles.append({
            "ID": item["id"], "Modo": "RAG", "Nivel": item["nivel"],
            "Pregunta": item["q"], "Resultado_Evaluacion": estado_final,
            "Consistente_3_de_3": "SI" if consistente else "NO",
            "Evidencia_Salida": sample_out
        })

    # --- CÁLCULO DE MÉTRICAS Y EXPORTACIÓN ---
    out_dir = Path(__file__).resolve().parent
    csv_path = out_dir / "benchmark_detalle_ia.csv"
    with open(csv_path, "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=detalles[0].keys())
        writer.writeheader()
        writer.writerows(detalles)

    print("\n" + "=" * 78)
    print(f"{'MODO':<12} | {'N':<4} | {'CORRECTAS':<9} | {'ALUCINAC.':<9} | {'ABST/ERR':<8} | {'EX (%)':<8} | {'TA (%)':<8} | {'TCE (%)':<8}")
    print("-" * 78)

    resumen = {}
    for modo in ["SQL", "RAG", "GLOBAL"]:
        subset = detalles if modo == "GLOBAL" else [d for d in detalles if d["Modo"] == modo]
        n = len(subset)
        corr = sum(1 for d in subset if d["Resultado_Evaluacion"] == "CORRECTA")
        aluc = sum(1 for d in subset if d["Resultado_Evaluacion"] == "ALUCINACION")
        abst = sum(1 for d in subset if d["Resultado_Evaluacion"] == "ABSTENCION_FALLO")
        cons = sum(1 for d in subset if d["Consistente_3_de_3"] == "SI")
        ex_pct = (corr / n) * 100
        ta_pct = (aluc / n) * 100
        tce_pct = (cons / n) * 100
        resumen[modo] = {"N": n, "Correctas": corr, "Alucinaciones": aluc, "Abstenciones_Fallo": abst, "EX": round(ex_pct, 2), "TA": round(ta_pct, 2), "TCE": round(tce_pct, 2)}
        print(f"{modo:<12} | {n:<4} | {corr:<9} | {aluc:<9} | {abst:<8} | {ex_pct:>6.2f}% | {ta_pct:>6.2f}% | {tce_pct:>6.2f}%")

    print("=" * 78)
    with open(out_dir / "benchmark_resumen_metricas.json", "w", encoding="utf-8") as jf:
        json.dump(resumen, jf, indent=2, ensure_ascii=False)
    print(f"Detalle exportado en: {csv_path}")

if __name__ == "__main__":
    run_benchmark()