schema = {
    "FACT_GASTOS": {
        "description": "Montos presupuestales de apertura (MONTO_PIA), modificado (MONTO_PIM) y ejecutado (MONTO_EJECUCION) en soles por fecha, ubigeo y clasificadores presupuestales.",
        "columns": {
            "Fecha_Key": {"description": "FK hacia Generico.DIM_FECHA", "type": "int", "example": 202301},
            "Grupo_Entidad_Key": {"description": "FK hacia Gastos.DIM_GRUPO_ENTIDAD", "type": "int", "example": 1},
            "Sec_Ejec_Key": {"description": "FK hacia Gastos.DIM_SEC_EJEC", "type": "int", "example": 10},
            "Ejecutora_Key": {"description": "FK hacia Gastos.DIM_EJECUTORA", "type": "int", "example": 25},
            "Ubigeo_Key": {"description": "FK hacia Generico.DIM_UBIGEO", "type": "int", "example": 150101},
            "Sec_Func_Key": {"description": "FK hacia Gastos.DIM_SEC_FUNC", "type": "int", "example": 45},
            "Programa_Presupuesto_Key": {"description": "FK hacia Gastos.DIM_PROGRAMA_PRESUPUESTO", "type": "int", "example": 82},
            "Tipo_Proyecto_Key": {"description": "FK hacia Gastos.DIM_TIPO_PROYECTO", "type": "int", "example": 2},
            "Producto_Proyecto_Key": {"description": "FK hacia Gastos.DIM_PRODUCTO_PROYECTO", "type": "int", "example": 301},
            "Actividad_Key": {"description": "FK hacia Gastos.DIM_ACTIVIDAD", "type": "int", "example": 501},
            "Funcion_Key": {"description": "FK hacia Gastos.DIM_FUNCION", "type": "int", "example": 18},
            "Division_Funcional_Key": {"description": "FK hacia Gastos.DIM_DIVISION_FUNCIONAL", "type": "int", "example": 40},
            "Grupo_Funcional_Key": {"description": "FK hacia Gastos.DIM_GRUPO_FUNCIONAL", "type": "int", "example": 88},
            "Meta_Key": {"description": "FK hacia Gastos.DIM_META", "type": "int", "example": 12},
            "Financiamiento_Key": {"description": "FK hacia Gastos.DIM_FINANCIAMIENTO", "type": "int", "example": 1},
            "Rubro_Key": {"description": "FK hacia Gastos.DIM_RUBRO", "type": "int", "example": 18},
            "Categoria_Key": {"description": "FK hacia Gastos.DIM_CATEGORIA", "type": "int", "example": 6},
            "Tipo_Transaccion_Key": {"description": "FK hacia Gastos.DIM_TIPO_TRANSACCION", "type": "int", "example": 2},
            "Generica_Key": {"description": "FK hacia Gastos.DIM_GENERICA", "type": "int", "example": 26},
            "MONTO_PIA": {"description": "Presupuesto Institucional de Apertura (PIA) en soles", "type": "float", "example": 1500000.00},
            "MONTO_PIM": {"description": "Presupuesto Institucional Modificado (PIM) en soles", "type": "float", "example": 1800000.00},
            "MONTO_EJECUCION": {"description": "Monto ejecutado del gasto presupuestal en soles", "type": "float", "example": 1400000.00}
        },
        "joins": {
            "Fecha_Key": "Generico.DIM_FECHA.Fecha_Key",
            "Ubigeo_Key": "Generico.DIM_UBIGEO.Ubigeo_Key",
            "Ejecutora_Key": "Gastos.DIM_EJECUTORA.Ejecutora_Key",
            "Generica_Key": "Gastos.DIM_GENERICA.Generica_Key",
            "Programa_Presupuesto_Key": "Gastos.DIM_PROGRAMA_PRESUPUESTO.Programa_Presupuesto_Key",
            "Producto_Proyecto_Key": "Gastos.DIM_PRODUCTO_PROYECTO.Producto_Proyecto_Key",
            "Actividad_Key": "Gastos.DIM_ACTIVIDAD.Actividad_key",
            "Funcion_Key": "Gastos.DIM_FUNCION.Funcion_Key",
            "Categoria_Key": "Gastos.DIM_CATEGORIA.Categoria_Key",
            "Rubro_Key": "Gastos.DIM_RUBRO.Rubro_Key",
            "Financiamiento_Key": "Gastos.DIM_FINANCIAMIENTO.Financiamiento_Key",
            "Meta_Key": "Gastos.DIM_META.Meta_Key",
            "Tipo_Proyecto_Key": "Gastos.DIM_TIPO_PROYECTO.Tipo_Proyecto_Key",
            "Division_Funcional_Key": "Gastos.DIM_DIVISION_FUNCIONAL.Division_Funcional_Key",
            "Grupo_Funcional_Key": "Gastos.DIM_GRUPO_FUNCIONAL.Grupo_Funcional_Key",
            "Grupo_Entidad_Key": "Gastos.DIM_GRUPO_ENTIDAD.Grupo_Entidad_Key",
            "Sec_Ejec_Key": "Gastos.DIM_SEC_EJEC.Sec_Ejec_Key",
            "Sec_Func_Key": "Gastos.DIM_SEC_FUNC.Sec_Func_Key",
            "Tipo_Transaccion_Key": "Gastos.DIM_TIPO_TRANSACCION.Tipo_Transaccion_Key"
        },
        "source_system": "Gastos",
    },
    "FACT_ATM": {
        "description": "Indicadores de acceso a agua y saneamiento de las Áreas Técnicas Municipales (ATM): centros poblados atendidos, sistemas convencionales/no convencionales, micromedición, presupuesto POI y cuotas JASS.",
        "columns": {
            "Municipalidad_Key": {"description": "FK hacia Atm.DIM_MUNICIPALIDAD", "type": "int", "example": 101},
            "Ubicacion_Key": {"description": "FK hacia Atm.DIM_UBICACION_ATM", "type": "int", "example": 15},
            "Fecha_Key": {"description": "FK hacia Generico.DIM_FECHA", "type": "int", "example": 202301},
            "CCPP_TOTAL": {"description": "Total de centros poblados en la municipalidad", "type": "float", "example": 80.0},
            "CCPP_SERV": {"description": "Centros poblados con servicio de agua", "type": "float", "example": 60.0},
            "CCPP_SIST_AGUA": {"description": "Centros poblados con sistema de agua", "type": "float", "example": 55.0},
            "CCPP_SIST_NCONV": {"description": "Centros poblados con sistema de agua no convencional", "type": "float", "example": 10.0},
            "CCPP_SIST_CONV": {"description": "Centros poblados con sistema de agua convencional", "type": "float", "example": 45.0},
            "CCPP_ABAST_CCPP": {"description": "Centros poblados abastecidos por un centro poblado vecino", "type": "float", "example": 5.0},
            "CCPP_HAB_01": {"description": "Centros poblados entre 2001 y 15000 habitantes", "type": "float", "example": 8.0},
            "CCPP_HAB_02": {"description": "Centros poblados entre 2001 y 15000 habitantes con servicio de agua", "type": "float", "example": 6.0},
            "CCPP_HAB_03": {"description": "Centros poblados entre 2001 y 15000 habitantes abastecidos por vecino", "type": "float", "example": 2.0},
            "CCPP_MICROMED": {"description": "Centros poblados con micromedición de agua", "type": "float", "example": 15.0},
            "MONTO_POI": {"description": "Monto asignado en el POI al Área Técnica Municipal en soles", "type": "float", "example": 45000.0},
            "PRESTADOR_CUOTA": {"description": "Número de JASS que cobran cuota familiar", "type": "float", "example": 20.0},
            "PRESTADOR_CUOTA_INCREM": {"description": "Número de JASS que incrementaron la cuota familiar", "type": "float", "example": 4.0},
            "PRESTADOR_CUOTA_SUNASS": {"description": "Número de JASS que aplican metodología SUNASS", "type": "float", "example": 12.0}
        },
        "joins": {
            "Municipalidad_Key": "Atm.DIM_MUNICIPALIDAD.Municipalidad_Key",
            "Ubicacion_Key": "Atm.DIM_UBICACION_ATM.Ubicacion_Key",
            "Fecha_Key": "Generico.DIM_FECHA.Fecha_Key"
        },
        "source_system": "Atm",
    },
    "FACT_ENAPRES": {
        "description": "Encuesta Nacional de Programas Presupuestales (ENAPRES) sobre acceso, potabilidad, procedencia y horas diarias de continuidad de agua potable y alcantarillado en hogares urbanos y rurales a nivel nacional.",
        "columns": {
            "Fecha_Key": {"description": "FK hacia Generico.DIM_FECHA", "type": "int", "example": 202301},
            "Ubigeo_Key": {"description": "FK hacia Generico.DIM_UBIGEO", "type": "int", "example": 150101},
            "129G": {"description": "Código numérico de fuente de agua (usar corchetes [129G])", "type": "nvarchar", "example": "1"},
            "129B": {"description": "Código si el agua es potable: '1'=Sí, '2'=No (usar corchetes [129B])", "type": "nvarchar", "example": "1"},
            "130Z": {"description": "Código si dispone de agua todos los días: '1'=Sí, '2'=No (usar corchetes [130Z])", "type": "nvarchar", "example": "1"},
            "130ZA": {"description": "Horas diarias de continuidad/disponibilidad de agua en el hogar entre 0 y 24 (usar SIEMPRE corchetes [130ZA])", "type": "float", "example": 20.0},
            "130ZB2": {"description": "Días por semana con servicio de agua entre 0 y 7 (usar corchetes [130ZB2])", "type": "float", "example": 7.0},
            "142A": {"description": "Código de conexión de servicio higiénico (usar corchetes [142A])", "type": "nvarchar", "example": "1"},
            "ProcedenciaAgua": {"description": "Descripción de la fuente principal de agua del hogar (Red pública dentro de la vivienda, Pozo, Río, Camión cisterna, etc.)", "type": "nvarchar", "example": "Red pública"},
            "DisponibilidadTodoDia": {"description": "Texto que indica disponibilidad toda la semana ('Sí' o 'No')", "type": "nvarchar", "example": "Sí"},
            "Potabilidad": {"description": "Texto que indica si el agua consumida es potable ('Sí' o 'No')", "type": "nvarchar", "example": "Sí"},
            "ConexionServicioHigienico": {"description": "Sistema de alcantarillado o baño del hogar", "type": "nvarchar", "example": "Red pública"}
        },
        "joins": {
            "Ubigeo_Key": "Generico.DIM_UBIGEO.Ubigeo_Key",
            "Fecha_Key": "Generico.DIM_FECHA.Fecha_Key"
        },
        "source_system": "Enapres",
    },
    "DIM_FECHA": {
        "description": "Dimensión temporal de los registros (años 2010 a 2024 según fuente).",
        "columns": {
            "Fecha_Key": {"description": "PK de fecha", "type": "int", "example": 202301},
            "ANIO": {"description": "Año en texto nvarchar, comparar como '2023'", "type": "nvarchar", "example": "2023"},
            "MES": {"description": "Mes en texto", "type": "nvarchar", "example": "10"},
            "SEMESTRE": {"description": "Semestre", "type": "nvarchar", "example": "SEM-I"}
        },
        "joins": {},
        "source_system": "Generico",
    },
    "DIM_UBIGEO": {
        "description": "Ubicación geográfica a nivel distrito, provincia, departamento y población.",
        "columns": {
            "Ubigeo_Key": {"description": "PK de ubigeo", "type": "int", "example": 150101},
            "UBIGEO_ID": {"description": "Código ubigeo", "type": "nvarchar", "example": "150101"},
            "DEPARTAMENTO": {"description": "Nombre del departamento en mayúsculas (ej. 'LIMA', 'AREQUIPA', 'CUSCO')", "type": "nvarchar", "example": "LIMA"},
            "PROVINCIA": {"description": "Nombre de la provincia", "type": "nvarchar", "example": "LIMA"},
            "DISTRITO": {"description": "Nombre del distrito", "type": "nvarchar", "example": "SAN MIGUEL"},
            "REGION": {"description": "Nombre de la región", "type": "nvarchar", "example": "Región Lima"},
            "POBLACION_DISTRITO": {"description": "Población del distrito", "type": "int", "example": 150000},
            "POBLACION_PROVINCIA": {"description": "Población de la provincia (repetida por distrito, usar MAX)", "type": "int", "example": 9500000},
            "POBLACION_DEPARTAMENTO": {"description": "Población total del departamento (se repite en cada fila de distrito, usar SIEMPRE MAX(POBLACION_DEPARTAMENTO) al agrupar por DEPARTAMENTO)", "type": "int", "example": 10628470}
        },
        "joins": {},
        "source_system": "Generico",
    },
    "DIM_MUNICIPALIDAD": {
        "description": "Datos de municipalidades y Áreas Técnicas Municipales (ATM).",
        "columns": {
            "Municipalidad_Key": {"description": "PK de municipalidad", "type": "int", "example": 101},
            "ATM": {"description": "Nombre de la municipalidad o ATM", "type": "nvarchar", "example": "SAN MATEO"},
            "ALCALDE": {"description": "Nombre del alcalde", "type": "nvarchar", "example": "JUAN PEREZ"},
            "ATM_GESTION": {"description": "Periodo o estado de gestión ATM", "type": "nvarchar", "example": "2023-2026"},
            "UNIDAD_ORGANICA": {"description": "Unidad orgánica a cargo del ATM", "type": "nvarchar", "example": "SUBGERENCIA DE SANEAMIENTO"},
            "CODIGO": {"description": "Código municipal", "type": "nvarchar", "example": "150101"}
        },
        "joins": {},
        "source_system": "Atm",
    },
    "DIM_UBICACION_ATM": {
        "description": "Departamento y provincia asociados a FACT_ATM.",
        "columns": {
            "Ubicacion_Key": {"description": "PK ubicación ATM", "type": "int", "example": 15},
            "DEPARTAMENTO": {"description": "Departamento de la ATM", "type": "nvarchar", "example": "PIURA"},
            "PROVINCIA": {"description": "Provincia de la ATM", "type": "nvarchar", "example": "PIURA"}
        },
        "joins": {},
        "source_system": "Atm",
    },
    "DIM_EJECUTORA": {
        "description": "Entidades ejecutoras del gasto público.",
        "columns": {
            "Ejecutora_Key": {"description": "PK ejecutora", "type": "int", "example": 25},
            "EJECUTORA": {"description": "Código ejecutora", "type": "nvarchar", "example": "001"},
            "EJECUTORA_NOMBRE": {"description": "Nombre de la entidad ejecutora", "type": "nvarchar", "example": "SEDAPAL"}
        },
        "joins": {},
        "source_system": "Gastos",
    },
    "DIM_GENERICA": {
        "description": "Clasificador de partidas genéricas y específicas del gasto.",
        "columns": {
            "Generica_Key": {"description": "PK genérica", "type": "int", "example": 26},
            "GENERICA": {"description": "Código genérica", "type": "nvarchar", "example": "2.6"},
            "GENERICA_NOMBRE": {"description": "Nombre de la genérica de gasto (ej. ADQUISICION DE ACTIVOS NO FINANCIEROS, BIENES Y SERVICIOS)", "type": "nvarchar", "example": "BIENES Y SERVICIOS"},
            "SUBGENERICA_NOMBRE": {"description": "Nombre de subgenérica", "type": "nvarchar", "example": "CONSTRUCCION DE EDIFICIOS Y ESTRUCTURAS"},
            "ESPECIFICA_NOMBRE": {"description": "Nombre de específica de gasto", "type": "nvarchar", "example": "INFRAESTRUCTURA DE AGUA Y SANEAMIENTO"}
        },
        "joins": {},
        "source_system": "Gastos",
    },
    "DIM_PRODUCTO_PROYECTO": {
        "description": "Productos y proyectos de inversión pública.",
        "columns": {
            "Producto_Proyecto_Key": {"description": "PK proyecto", "type": "int", "example": 301},
            "PRODUCTO_PROYECTO": {"description": "Código SNIP/CUI", "type": "nvarchar", "example": "2400123"},
            "PRODUCTO_PROYECTO_NOMBRE": {"description": "Nombre del proyecto o producto", "type": "nvarchar", "example": "MEJORAMIENTO DEL SISTEMA DE AGUA POTABLE"}
        },
        "joins": {},
        "source_system": "Gastos",
    },
    "DIM_ACTIVIDAD": {
        "description": "Actividades u obras presupuestales.",
        "columns": {
            "Actividad_key": {"description": "PK actividad", "type": "int", "example": 501},
            "ACTIVIDAD_ACCION_OBRA": {"description": "Código actividad", "type": "nvarchar", "example": "5000001"},
            "ACTIVIDAD_ACCION_OBRA_NOMBRE": {"description": "Nombre de actividad u obra", "type": "nvarchar", "example": "MANTENIMIENTO DE REDES DE AGUA"}
        },
        "joins": {},
        "source_system": "Gastos",
    },
    "DIM_PROGRAMA_PRESUPUESTO": {
        "description": "Programas presupuestales.",
        "columns": {
            "Programa_Presupuesto_Key": {"description": "PK programa", "type": "int", "example": 82},
            "PROGRAMA_PPTO": {"description": "Código programa", "type": "nvarchar", "example": "0082"},
            "PROGRAMA_PPTO_NOMBRE": {"description": "Nombre del programa presupuestal", "type": "nvarchar", "example": "PROGRAMA NACIONAL DE SANEAMIENTO RURAL"}
        },
        "joins": {},
        "source_system": "Gastos",
    },
    "DIM_FUNCION": {
        "description": "Funciones del Estado.",
        "columns": {
            "Funcion_Key": {"description": "PK función", "type": "int", "example": 18},
            "FUNCION": {"description": "Código función", "type": "nvarchar", "example": "18"},
            "FUNCION_NOMBRE": {"description": "Nombre de la función", "type": "nvarchar", "example": "SANEAMIENTO"}
        },
        "joins": {},
        "source_system": "Gastos",
    },
    "DIM_CATEGORIA": {
        "description": "Categorías de gasto presupuestal.",
        "columns": {
            "Categoria_Key": {"description": "PK categoría", "type": "int", "example": 6},
            "CATEGORIA_GASTO": {"description": "Código categoría", "type": "nvarchar", "example": "6"},
            "CATEGORIA_GASTO_NOMBRE": {"description": "Nombre categoría de gasto", "type": "nvarchar", "example": "GASTOS DE CAPITAL"}
        },
        "joins": {},
        "source_system": "Gastos",
    },
    "DIM_FINANCIAMIENTO": {
        "description": "Fuentes de financiamiento.",
        "columns": {
            "Financiamiento_Key": {"description": "PK financiamiento", "type": "int", "example": 1},
            "FUENTE_FINANCIAMIENTO": {"description": "Código fuente", "type": "nvarchar", "example": "1"},
            "FUENTE_FINANCIAMIENTO_NOMBRE": {"description": "Nombre de la fuente de financiamiento", "type": "nvarchar", "example": "RECURSOS ORDINARIOS"}
        },
        "joins": {},
        "source_system": "Gastos",
    },
    "DIM_RUBRO": {
        "description": "Rubros presupuestarios.",
        "columns": {
            "Rubro_Key": {"description": "PK rubro", "type": "int", "example": 18},
            "RUBRO": {"description": "Código rubro", "type": "nvarchar", "example": "18"},
            "RUBRO_NOMBRE": {"description": "Nombre del rubro", "type": "nvarchar", "example": "CANON Y SOBRECANON"}
        },
        "joins": {},
        "source_system": "Gastos",
    },
    "DIM_META": {
        "description": "Metas presupuestales.",
        "columns": {
            "Meta_Key": {"description": "PK meta", "type": "int", "example": 12},
            "META": {"description": "Código meta", "type": "nvarchar", "example": "0012"},
            "FINALIDAD": {"description": "Código finalidad", "type": "nvarchar", "example": "0001"},
            "META_NOMBRE": {"description": "Nombre de la meta presupuestal", "type": "nvarchar", "example": "OPERACION Y MANTENIMIENTO DE AGUA POTABLE"}
        },
        "joins": {},
        "source_system": "Gastos",
    },
    "DIM_TIPO_PROYECTO": {
        "description": "Tipos de proyecto o actividad.",
        "columns": {
            "Tipo_Proyecto_Key": {"description": "PK tipo proyecto", "type": "int", "example": 2},
            "TIPO_ACT_PROY": {"description": "Código tipo proyecto", "type": "nvarchar", "example": "2"},
            "TIPO_ACT_PROY_NOMBRE": {"description": "Nombre tipo proyecto", "type": "nvarchar", "example": "PROYECTOS"}
        },
        "joins": {},
        "source_system": "Gastos",
    },
    "DIM_DIVISION_FUNCIONAL": {
        "description": "Divisiones funcionales.",
        "columns": {
            "Division_Funcional_Key": {"description": "PK división funcional", "type": "int", "example": 40},
            "DIVISION_FUNCIONAL": {"description": "Código división funcional", "type": "nvarchar", "example": "040"},
            "DIVISION_FUNCIONAL_NOMBRE": {"description": "Nombre división funcional", "type": "nvarchar", "example": "SANEAMIENTO"}
        },
        "joins": {},
        "source_system": "Gastos",
    },
    "DIM_GRUPO_FUNCIONAL": {
        "description": "Grupos funcionales.",
        "columns": {
            "Grupo_Funcional_Key": {"description": "PK grupo funcional", "type": "int", "example": 88},
            "GRUPO_FUNCIONAL": {"description": "Código grupo funcional", "type": "nvarchar", "example": "0088"},
            "GRUPO_FUNCIONAL_NOMBRE": {"description": "Nombre grupo funcional", "type": "nvarchar", "example": "SANEAMIENTO URBANO"}
        },
        "joins": {},
        "source_system": "Gastos",
    },
    "DIM_GRUPO_ENTIDAD": {
        "description": "Grupos de entidades.",
        "columns": {
            "Grupo_Entidad_Key": {"description": "PK grupo entidad", "type": "int", "example": 1},
            "GRUPO_ENTIDAD": {"description": "Código grupo entidad", "type": "nvarchar", "example": "01"},
            "GRUPO_ENTIDAD_NOMBRE": {"description": "Nombre grupo entidad", "type": "nvarchar", "example": "EMPRESAS MUNICIPALES"}
        },
        "joins": {},
        "source_system": "Gastos",
    },
    "DIM_SEC_EJEC": {
        "description": "Código de secuencia ejecutora.",
        "columns": {
            "Sec_Ejec_Key": {"description": "PK secuencia ejecutora", "type": "int", "example": 10},
            "SEC_EJEC": {"description": "Código secuencia ejecutora", "type": "nvarchar", "example": "0010"}
        },
        "joins": {},
        "source_system": "Gastos",
    },
    "DIM_SEC_FUNC": {
        "description": "Código de secuencia funcional.",
        "columns": {
            "Sec_Func_Key": {"description": "PK secuencia funcional", "type": "int", "example": 45},
            "SEC_FUNC": {"description": "Código secuencia funcional", "type": "nvarchar", "example": "0045"}
        },
        "joins": {},
        "source_system": "Gastos",
    },
    "DIM_TIPO_TRANSACCION": {
        "description": "Tipos de transacción presupuestal.",
        "columns": {
            "Tipo_Transaccion_Key": {"description": "PK tipo transacción", "type": "int", "example": 2},
            "TIPO_TRANSACCION": {"description": "Código tipo transacción", "type": "nvarchar", "example": "2"}
        },
        "joins": {},
        "source_system": "Gastos",
    }
}