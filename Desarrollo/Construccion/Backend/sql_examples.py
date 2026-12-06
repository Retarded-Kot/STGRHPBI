sql_examples = [
    {
        "question": "¿Cuáles fueron los 5 departamentos con mayor monto de ejecución en el año 2023?",
        "query": """
SELECT TOP 5 U.DEPARTAMENTO, SUM(F.MONTO_EJECUCION) AS TOTAL_EJECUCION
FROM Gastos.FACT_GASTOS F
JOIN Generico.DIM_UBIGEO U ON F.Ubigeo_Key = U.Ubigeo_Key
JOIN Generico.DIM_FECHA D ON F.Fecha_Key = D.Fecha_Key
WHERE D.ANIO = '2023'
GROUP BY U.DEPARTAMENTO
ORDER BY TOTAL_EJECUCION DESC;
        """
    },
    {
        "question": "¿Cuál fue el porcentaje de eficacia de ejecución respecto al PIA en el año 2023?",
        "query": """
SELECT (SUM(F.MONTO_EJECUCION) / NULLIF(SUM(F.MONTO_PIA), 0)) * 100.0 AS EFICACIA_PIA
FROM Gastos.FACT_GASTOS F
JOIN Generico.DIM_FECHA D ON F.Fecha_Key = D.Fecha_Key
WHERE D.ANIO = '2023';
        """
    },
    {
        "question": "Muestra la suma del PIA por nombre de genérica de gasto en el año 2023 de mayor a menor.",
        "query": """
SELECT G.GENERICA_NOMBRE, SUM(F.MONTO_PIA) AS TOTAL_PIA
FROM Gastos.FACT_GASTOS F
JOIN Gastos.DIM_GENERICA G ON F.Generica_Key = G.Generica_Key
JOIN Generico.DIM_FECHA D ON F.Fecha_Key = D.Fecha_Key
WHERE D.ANIO = '2023'
GROUP BY G.GENERICA_NOMBRE
ORDER BY TOTAL_PIA DESC;
        """
    },
    {
        "question": "¿Cuáles son los 10 distritos de Lima en 2023 con continuidad máxima del servicio de agua de al menos 16 horas diarias?",
        "query": """
SELECT TOP 10 U.DISTRITO, MAX(E.[130ZA]) AS MAX_HORAS_AGUA
FROM Enapres.FACT_ENAPRES E
JOIN Generico.DIM_FECHA D ON E.Fecha_Key = D.Fecha_Key
JOIN Generico.DIM_UBIGEO U ON E.Ubigeo_Key = U.Ubigeo_Key
WHERE D.ANIO = '2023'
  AND U.DEPARTAMENTO = 'LIMA'
  AND E.[130ZA] >= 16
GROUP BY U.DISTRITO
ORDER BY MAX_HORAS_AGUA DESC, U.DISTRITO ASC;
        """
    },
    {
        "question": "¿Cuál fue el promedio de horas diarias de agua (130ZA) en el departamento de Arequipa en 2023?",
        "query": """
SELECT AVG(E.[130ZA]) AS PROMEDIO_HORAS
FROM Enapres.FACT_ENAPRES E
JOIN Generico.DIM_UBIGEO U ON E.Ubigeo_Key = U.Ubigeo_Key
JOIN Generico.DIM_FECHA D ON E.Fecha_Key = D.Fecha_Key
WHERE U.DEPARTAMENTO = 'AREQUIPA' AND D.ANIO = '2023';
        """
    },
    {
        "question": "¿De dónde proviene principalmente el agua en el departamento de Cajamarca en 2023?",
        "query": """
SELECT TOP 1 E.ProcedenciaAgua, COUNT(*) AS CANTIDAD
FROM Enapres.FACT_ENAPRES E
JOIN Generico.DIM_UBIGEO U ON E.Ubigeo_Key = U.Ubigeo_Key
JOIN Generico.DIM_FECHA D ON E.Fecha_Key = D.Fecha_Key
WHERE U.DEPARTAMENTO = 'CAJAMARCA' AND D.ANIO = '2023'
GROUP BY E.ProcedenciaAgua
ORDER BY CANTIDAD DESC;
        """
    },
    {
        "question": "¿Cuáles son los 5 departamentos con mayor cantidad de centros poblados con servicio de agua (CCPP_SERV) en 2023?",
        "query": """
SELECT TOP 5 U.DEPARTAMENTO, SUM(A.CCPP_SERV) AS TOTAL_CCPP_SERV
FROM Atm.FACT_ATM A
JOIN Atm.DIM_UBICACION_ATM U ON A.Ubicacion_Key = U.Ubicacion_Key
JOIN Generico.DIM_FECHA D ON A.Fecha_Key = D.Fecha_Key
WHERE D.ANIO = '2023'
GROUP BY U.DEPARTAMENTO
ORDER BY TOTAL_CCPP_SERV DESC;
        """
    },
    {
        "question": "¿Cuál fue el monto POI total asignado a las Áreas Técnicas Municipales en el año 2023?",
        "query": """
SELECT SUM(A.MONTO_POI) AS TOTAL_MONTO_POI
FROM Atm.FACT_ATM A
JOIN Generico.DIM_FECHA D ON A.Fecha_Key = D.Fecha_Key
WHERE D.ANIO = '2023';
        """
    },
    {
        "question": "¿Cuáles son los 5 departamentos con mayor población departamental?",
        "query": """
SELECT TOP 5 DEPARTAMENTO, MAX(POBLACION_DEPARTAMENTO) AS TOTAL_POBLACION
FROM Generico.DIM_UBIGEO
GROUP BY DEPARTAMENTO
ORDER BY TOTAL_POBLACION DESC;
        """
    }
]