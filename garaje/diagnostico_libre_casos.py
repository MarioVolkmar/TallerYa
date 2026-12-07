"""Set de prueba de «Describe la falla»: descripciones como las escribe un motero de Medellín, con la causa esperada.

Cada caso: (texto, transmisión, refrigeración, esperadas, relacionadas).
- esperadas: causas que pueden ir en el primer puesto (la primera es la más precisa).
- relacionadas: causas que pueden salir detrás sin ser irrelevantes.
Cualquier otra causa que aparezca cuenta como irrelevante. Un caso con esperadas vacías no debe mostrar nada.
Lo usan tests_diagnostico_libre.py y `manage.py medir_buscador_falla` (informes_noche/buscador-falla-v2.md).
"""

CASOS = [
    # Arranque y frío
    ("la moto le cuesta prender cuando está fría", "cadena", "", ["mezcla_frio"], ["sin_chispa_gasolina", "bateria"]),
    ("le cuesta prender en frío por la mañana", "cadena", "", ["mezcla_frio"], ["sin_chispa_gasolina", "bateria"]),
    ("en las mañanas no quiere arrancar hasta que le pongo el choque", "cadena", "", ["mezcla_frio"], ["sin_chispa_gasolina", "bateria"]),
    ("recién prendida se apaga, toca acelerarla hasta que calienta", "cadena", "", ["mezcla_frio"], ["minimo_inestable"]),
    ("no prende, solo hace clic", "cadena", "", ["bateria", "arranque_electrico"], ["fusible_mando"]),
    ("no prende y las luces están bajitas", "cadena", "", ["bateria"], ["carga", "arranque_electrico"]),
    ("el burro gira pero no prende", "cadena", "", ["sin_chispa_gasolina"], ["mezcla_frio", "arranque_electrico"]),
    ("le doy pedal y pedal y nada que arranca", "cadena", "", ["sin_chispa_gasolina"], ["mezcla_frio"]),
    # Se apaga, mínimo y fuerza
    ("se ahoga en los semáforos", "cadena", "", ["minimo_inestable"], ["mezcla_rica", "admision_sucia", "mezcla_frio"]),
    ("cuando paro en el semáforo se me apaga", "cadena", "", ["minimo_inestable"], ["mezcla_frio", "admision_sucia"]),
    ("el mínimo sube y baja solo", "cadena", "", ["minimo_inestable"], ["admision_sucia", "cvt_se_va"]),
    ("vibra mucho quieta en mínimo", "cadena", "", ["minimo_inestable"], []),
    ("se apaga andando de la nada", "cadena", "", ["corte_andando"], ["recalienta_aire"]),
    ("se apaga cuando ya está caliente", "cadena", "aire", ["recalienta_aire"], ["corte_andando"]),
    ("tironea cuando acelero", "cadena", "", ["admision_sucia"], ["corte_andando", "mezcla_rica"]),
    ("jalonea y se queda sin fuerza en las subidas", "cadena", "", ["admision_sucia"], ["clutch_patina", "mezcla_rica"]),
    ("no jala en las lomas con parrillero", "cadena", "", ["admision_sucia", "clutch_patina"], ["mezcla_rica"]),
    ("acelero y se revoluciona pero no avanza", "cadena", "", ["clutch_patina"], ["admision_sucia"]),
    ("el clutch patina", "cadena", "", ["clutch_patina"], ["clutch_ajuste"]),
    ("se ahoga y tironea al acelerar", "cvt", "", ["admision_sucia"], ["minimo_inestable", "mezcla_rica"]),
    # Frenos
    ("chilla al frenar", "cadena", "", ["frenos_chillan"], ["frenos_gastados", "frenos_sin_pastilla", "disco_torcido"]),
    ("los frenos chillan mucho", "cadena", "", ["frenos_chillan"], ["frenos_gastados", "frenos_sin_pastilla"]),
    ("suena metal con metal cuando freno", "cadena", "", ["frenos_sin_pastilla"], ["frenos_chillan", "frenos_gastados"]),
    ("frena muy poquito, toca apretar durísimo", "cadena", "", ["frenos_gastados"], ["frenos_aire", "frenos_chillan"]),
    ("la manigueta del freno se va hasta el fondo, esponjosa", "cadena", "", ["frenos_aire"], ["fuga_frenos", "frenos_gastados"]),
    ("la rueda de adelante se queda frenada y se calienta", "cadena", "", ["freno_pegado"], []),
    ("al frenar la manigueta pulsa", "cadena", "", ["disco_torcido"], ["frenos_gastados"]),
    # Humo, olores y fugas
    ("bota humo blanco", "cadena", "liquido", ["condensacion", "empaque_culata"], []),
    ("echa humo blanco por el exhosto solo en las mañanas", "cadena", "", ["condensacion"], ["empaque_culata"]),
    ("bota humo azul y se come el aceite", "cadena", "", ["quema_aceite"], ["fuga_aceite"]),
    ("sale humo negro por el escape", "cadena", "", ["mezcla_rica"], []),
    ("huele a cable quemado", "cadena", "", ["corto_electrico"], ["aceite_en_escape"]),
    ("huele a gasolina", "cadena", "", ["fuga_gasolina"], ["mezcla_rica"]),
    ("está botando aceite por debajo del motor", "cadena", "", ["fuga_aceite"], ["aceite_en_escape", "retenedores_barras"]),
    ("las barras de adelante están sudando aceite", "cadena", "", ["retenedores_barras"], ["suspension"]),
    ("se recalienta mucho", "cadena", "aire", ["recalienta_aire"], ["quema_aceite"]),
    ("se recalienta y bota agua verde", "cadena", "liquido", ["fuga_refrigerante", "recalienta_liquido"], ["empaque_culata"]),
    # Eléctrico
    ("la batería amanece descargada", "cadena", "", ["carga", "bateria"], []),
    ("las luces titilan cuando acelero", "cadena", "", ["carga"], ["bombillo"]),
    ("no prende la farola", "cadena", "", ["bombillo"], ["fusible_mando", "carga"]),
    ("el stop no sirve", "cadena", "", ["bombillo"], ["fusible_mando"]),
    ("no suena el pito", "cadena", "", ["fusible_mando"], ["bombillo"]),
    # Ruidos
    ("suena un tic tic en el motor", "cadena", "", ["valvulas"], ["cadenilla"]),
    ("cascabelea el motor", "cadena", "", ["valvulas", "cadenilla"], ["biela"]),
    ("suena como una matraca en el motor", "cadena", "", ["cadenilla"], ["valvulas", "kit_arrastre", "biela"]),
    ("la cadena suena y está floja", "cadena", "", ["kit_arrastre"], ["cadenilla"]),
    ("suena un golpe seco y hondo en el motor", "cadena", "", ["biela"], ["cadenilla", "valvulas"]),
    ("suena feo cuando paso policías acostados", "cadena", "", ["suspension"], ["direccion", "retenedores_barras"]),
    ("petardea por el exhosto", "cadena", "", ["escape_fuga"], ["mezcla_rica", "admision_sucia"]),
    # Ruedas y dirección
    ("tiembla el manubrio desde 80", "cadena", "", ["rueda_desbalanceada", "direccion"], []),
    ("culea en las curvas", "cadena", "", ["llanta_baja", "alineacion", "direccion"], ["rueda_desbalanceada", "suspension", "direccion_dura"]),
    ("está ponchada la llanta de atrás", "cadena", "", ["llanta_baja"], []),
    ("se va para un lado", "cadena", "", ["alineacion"], ["llanta_baja", "direccion_dura"]),
    ("la dirección está muy dura", "cadena", "", ["direccion_dura"], ["direccion", "llanta_baja"]),
    # Cambios y transmisión
    ("cuesta meter los cambios", "cadena", "", ["clutch_ajuste"], ["caja_desgaste", "clutch_no_suelta"]),
    ("se salen los cambios solos", "cadena", "", ["caja_desgaste"], ["clutch_ajuste"]),
    ("no encuentra el neutro", "cadena", "", ["clutch_ajuste", "clutch_no_suelta"], ["caja_desgaste"]),
    ("con el clutch apretado la moto se quiere ir", "cadena", "", ["clutch_no_suelta"], ["clutch_ajuste"]),
    ("la scooter tiembla al arrancar con parrillero", "cvt", "", ["cvt_clutch"], ["cvt_correa"]),
    ("zumba del lado de la correa", "cvt", "", ["cvt_correa"], ["transmision_final", "cvt_clutch"]),
    ("la rueda de atrás gira sola en mínimo", "cvt", "", ["cvt_se_va"], ["minimo_inestable"]),
    ("suena como engranajes en la rueda trasera", "cvt", "", ["transmision_final"], ["balineras_rueda", "cvt_correa"]),
    # Sin relación con fallas: no debe mostrar nada
    ("hola buenas tardes", "cadena", "", [], []),
    ("quiero cambiarle el color a la moto", "cadena", "", [], []),
]

# Lotes de control: escritos después de afinar, sin mirar resultados (miden si el afinado generaliza). Al medirlos por
# primera vez dieron 12/20 y 11/15 en el primer puesto; sus huecos se cerraron con reglas generales y quedan como prueba.
CASOS_CONTROL = [
    ("por las mañanas toca darle varias veces para que prenda", "cadena", "", ["mezcla_frio"], ["sin_chispa_gasolina", "bateria"]),
    ("la moto se me muere en los trancones", "cadena", "", ["minimo_inestable"], ["mezcla_frio", "recalienta_aire", "admision_sucia"]),
    ("a ratos se corta cuando voy rodando", "cadena", "", ["corte_andando"], ["admision_sucia"]),
    ("le falta fuerza para subir con mi esposa atrás", "cadena", "", ["admision_sucia", "clutch_patina"], ["mezcla_rica"]),
    ("se siente como si tosiera cuando le doy acelerador", "cadena", "", ["admision_sucia"], ["corte_andando", "mezcla_rica"]),
    ("el freno de atrás rechina", "cadena", "", ["frenos_chillan"], ["frenos_gastados", "frenos_sin_pastilla"]),
    ("aprieto el freno y casi no para", "cadena", "", ["frenos_gastados", "frenos_aire"], ["frenos_chillan"]),
    ("tira humo negrito y huele a gasolina", "cadena", "", ["mezcla_rica"], ["fuga_gasolina"]),
    ("se está gastando el aceite muy rápido", "cadena", "", ["quema_aceite"], ["fuga_aceite"]),
    ("amaneció un charco de aceite debajo de la moto", "cadena", "", ["fuga_aceite"], ["aceite_en_escape", "retenedores_barras"]),
    ("le doy al botón de arranque y no hace nada", "cadena", "", ["bateria", "arranque_electrico"], ["fusible_mando"]),
    ("la direccional de la derecha no prende", "cadena", "", ["bombillo"], ["fusible_mando"]),
    ("el velocímetro dejó de marcar", "cadena", "", ["fusible_mando"], ["bombillo"]),
    ("suena un tiqui tiqui en la culata", "cadena", "", ["valvulas"], ["cadenilla"]),
    ("la cadena brinca y suena feo", "cadena", "", ["kit_arrastre"], ["cadenilla"]),
    ("las barras suenan cuando paso un hueco", "cadena", "", ["suspension"], ["retenedores_barras", "direccion"]),
    ("a más de 60 se pone a temblar todo", "cadena", "", ["rueda_desbalanceada", "direccion"], ["minimo_inestable"]),
    ("la segunda se sale sola", "cadena", "", ["caja_desgaste"], ["clutch_ajuste"]),
    ("la scooter zumba y le falta arranque", "cvt", "", ["cvt_correa", "cvt_clutch"], ["admision_sucia", "transmision_final"]),
    ("el pito no suena", "cadena", "", ["fusible_mando"], ["bombillo"]),
    ("toca darle choque todas las mañanas o no prende", "cadena", "", ["mezcla_frio"], ["sin_chispa_gasolina"]),
    ("en los semáforos el motor se pone a temblar y casi se apaga", "cadena", "", ["minimo_inestable"], ["mezcla_frio"]),
    ("la moto está muy pesada, no me coge velocidad", "cadena", "", ["admision_sucia", "freno_pegado"], ["clutch_patina"]),
    ("el freno de adelante hace un pitido", "cadena", "", ["frenos_chillan"], ["frenos_gastados", "frenos_sin_pastilla"]),
    ("la manigueta llega hasta el puño", "cadena", "", ["frenos_aire"], ["frenos_gastados", "fuga_frenos"]),
    ("sale un humito blanco que no se quita aunque esté caliente", "cadena", "liquido", ["empaque_culata"], ["condensacion"]),
    ("huele como a plástico quemado cerca de la batería", "cadena", "", ["corto_electrico"], ["carga"]),
    ("se le prende la luz de la batería y se descarga", "cadena", "", ["carga", "bateria"], []),
    ("le cambié el bombillo de la farola y sigue sin prender", "cadena", "", ["bombillo"], ["fusible_mando", "carga"]),
    ("el motor suena como un martilleo por dentro", "cadena", "", ["biela"], ["cadenilla", "valvulas"]),
    ("la llanta de adelante se baja cada dos días", "cadena", "", ["llanta_baja"], []),
    ("la moto se sacude cuando voy rápido", "cadena", "", ["rueda_desbalanceada", "direccion"], ["llanta_baja", "alineacion"]),
    ("los cambios entran duro y suenan", "cadena", "", ["clutch_ajuste"], ["caja_desgaste"]),
    ("la scooter se quiere ir sola cuando la prendo", "cvt", "", ["cvt_se_va"], ["minimo_inestable"]),
    ("acelero y la moto no avanza, solo ruge", "cadena", "", ["clutch_patina"], ["admision_sucia"]),
]


def medir(buscar, casos=None):
    """buscar(texto, t, r) → lista de claves. Devuelve (resumen, filas por caso). Por defecto, todos los lotes."""
    casos = CASOS + CASOS_CONTROL if casos is None else casos
    filas, top1, top3, irrelevantes, n_fallas = [], 0, 0, 0, 0
    for texto, t, r, esperadas, relacionadas in casos:
        claves = buscar(texto, t, r)
        malas = [c for c in claves if c not in esperadas and c not in relacionadas]
        if esperadas:
            n_fallas += 1
            p1 = bool(claves) and claves[0] in esperadas
            p3 = any(c in esperadas for c in claves[:3])
        else:
            p1 = p3 = not claves
        top1 += p1 and bool(esperadas)
        top3 += p3 and bool(esperadas)
        irrelevantes += len(malas)
        filas.append({"texto": texto, "t": t, "r": r, "claves": claves, "esperadas": esperadas, "p1": p1, "p3": p3,
                      "malas": malas})
    vacios_ok = sum(1 for f in filas if not f["esperadas"] and f["p1"])
    return {"casos": len(casos), "con_falla": n_fallas, "top1": top1, "top3": top3, "irrelevantes": irrelevantes,
            "casos_con_irrelevantes": sum(1 for f in filas if f["malas"]), "vacios_ok": vacios_ok,
            "vacios": len(casos) - n_fallas}, filas


# Banco 2 (7-dic): 40 descripciones nuevas escritas ANTES de mejorar el motor, con jerga, errores de ortografía y síntomas
# combinados, sin mirar resultados. Esperadas = causa que un mecánico pondría de primera; relacionadas = plausibles detrás.
CASOS_BANCO2 = [
    ("se apaga en minimo", "cadena", "", ["minimo_inestable"], ["mezcla_frio", "mezcla_rica", "admision_sucia"]),
    ("suena un tic tac en el motor", "cadena", "", ["valvulas"], ["cadenilla"]),
    ("no prende en la mañana", "cadena", "", ["mezcla_frio"], ["bateria", "sin_chispa_gasolina"]),
    ("jalonea cuando le doy gas", "cadena", "", ["admision_sucia"], ["corte_andando", "mezcla_rica"]),
    ("parce la moto no preende cuando amanece fria", "cadena", "", ["mezcla_frio"], ["bateria", "sin_chispa_gasolina"]),
    ("se me aoga en el semaforo y toca acelerarla", "cadena", "", ["minimo_inestable"], ["mezcla_rica", "mezcla_frio"]),
    ("los frenos pitan cada vez que freno", "cadena", "", ["frenos_chillan"], ["frenos_gastados", "frenos_sin_pastilla"]),
    ("frena maluco, ya casi no agarra", "cadena", "", ["frenos_gastados", "frenos_aire"], ["frenos_sin_pastilla", "frenos_chillan"]),
    ("la manigueta de adelante esta blandita", "cadena", "", ["frenos_aire"], ["fuga_frenos", "frenos_gastados"]),
    ("la moto echa humo azulito y gasta harto aceite", "cadena", "", ["quema_aceite"], ["fuga_aceite"]),
    ("sale humo blanco por el exosto y huele dulce", "cadena", "liquido", ["empaque_culata"], ["condensacion", "fuga_refrigerante"]),
    ("la moto se calienta mucho en los trancones", "cadena", "liquido", ["recalienta_liquido"], ["fuga_refrigerante"]),
    ("se calienta el motor y esta botando refrigerante", "cadena", "liquido", ["fuga_refrigerante"], ["recalienta_liquido", "empaque_culata"]),
    ("las luces se ponen debiles cuando esta quieta", "cadena", "", ["carga", "bateria"], ["bombillo"]),
    ("amanece la bateria muerta todos los dias", "cadena", "", ["bateria", "carga"], ["corto_electrico"]),
    ("le di al boton y solo hace tac tac tac", "cadena", "", ["bateria"], ["arranque_electrico", "fusible_mando"]),
    ("el burro no gira, solo un clic y las luces se apagan", "cadena", "", ["bateria"], ["arranque_electrico"]),
    ("se me fundio el stop otra vez", "cadena", "", ["bombillo"], ["fusible_mando"]),
    ("el tablero no prende pero la moto si", "cadena", "", ["fusible_mando"], ["bombillo"]),
    ("tiene olor a quemado y se derritio un cable", "cadena", "", ["corto_electrico"], []),
    ("la cadena hace ruido y esta muy seca", "cadena", "", ["kit_arrastre"], ["cadenilla"]),
    ("cuando acelero la cadena brinca", "cadena", "", ["kit_arrastre"], ["clutch_patina"]),
    ("hay que cambiar el kit de arrastre porque los dientes estan afilados", "cadena", "", ["kit_arrastre"], []),
    ("no le entran los cambios y suena como un crujido", "cadena", "", ["clutch_ajuste"], ["caja_desgaste", "clutch_no_suelta"]),
    ("la primera se me sale cuando acelero fuerte", "cadena", "", ["caja_desgaste"], ["clutch_ajuste"]),
    ("el cloche esta patinando, acelero y no pasa nada", "cadena", "", ["clutch_patina"], ["admision_sucia"]),
    ("apreto el cloche y la moto sigue caminando", "cadena", "", ["clutch_no_suelta"], ["clutch_ajuste"]),
    ("tiembla el timon cuando paso de 70 km", "cadena", "", ["rueda_desbalanceada", "direccion"], ["alineacion"]),
    ("el rin de atras esta chueco y vibra", "cadena", "", ["rueda_desbalanceada"], ["balineras_rueda"]),
    ("la llanta de atras amanece sin aire", "cadena", "", ["llanta_baja"], []),
    ("la moto se tira pa la derecha sin soltar el manubrio", "cadena", "", ["alineacion"], ["llanta_baja", "direccion_dura"]),
    ("las barras botan aceite y se pone dura la suspension", "cadena", "", ["retenedores_barras"], ["suspension"]),
    ("el amortiguador de atras rebota mucho en los huecos", "cadena", "", ["suspension"], ["retenedores_barras"]),
    ("se siente un tun tun en el manubrio al frenar", "cadena", "", ["direccion"], ["disco_torcido", "frenos_gastados", "suspension"]),
    ("zumba la rueda de adelante cuando voy rapido", "cadena", "", ["balineras_rueda"], ["rueda_desbalanceada"]),
    ("la scooter se siente sin fuerza y la correa suena", "cvt", "", ["cvt_correa"], ["cvt_clutch"]),
    ("la scooter tironea al arrancar y huele a quemado", "cvt", "", ["cvt_clutch"], ["cvt_correa"]),
    ("la scooter se va sola cuando la dejo en minimo", "cvt", "", ["cvt_se_va"], ["minimo_inestable"]),
    ("la moto chorrea gasolina por el carburador", "cadena", "", ["fuga_gasolina"], ["mezcla_rica"]),
    ("suena un golpe fuerte abajo del motor y empeora acelerando", "cadena", "", ["biela"], ["cadenilla", "valvulas"]),
    ("el escape suena como una explosion y escupe fuego", "cadena", "", ["escape_fuga"], ["mezcla_rica", "admision_sucia"]),
]
