"""
Default game templates. Admin can use these or create custom rounds.
"""

# Duración sugerida (segundos) para cada tipo de juego en fase active
ROUND_DURATIONS = {
    1: 90,   # Ordenar — necesita tiempo para pensar
    2: 45,   # Preferencias — decisión rápida e intuitiva
    3: 60,   # Numérico — estimación
    4: 30,   # Trivia — o lo sabes o no lo sabes
}

GAME_TEMPLATES = [
    # ─────────────────────────────────────────────────────────────────────────
    # JUEGO 1: Ordenar
    # ─────────────────────────────────────────────────────────────────────────

{
        "title": "🔢 Ordena como puedas",
        "rounds": [
            {
                "topic": "Personajes made in Spain",
                "question": "Ordena a estas leyendas de MENOR a MAYOR edad",
                "options": ["Belén Esteban", "Leticia Sabater", "Kiko Rivera", "Falete"],
                "correct_answer": '["Kiko Rivera", "Falete", "Belén Esteban", "Leticia Sabater"]'
            },
            
            {
                "topic": "Bebebidas",
                "question": "Ordena estas bebidas de MENOS a MÁS graduación",
                "options": ["Jägermeister", "Licor 43", "Vodka Absolut", "Baileys"],
                "correct_answer": '["Baileys", "Licor 43", "Jägermeister", "Vodka Absolut"]'
            },
            
            {
                "topic": "Eurovisión",
                "question": "Ordena de MEJOR a PEOR puesto en Eurovisión",
                "options": ["Rodolfo Chikilicuatre", "Melody", "Chanel", "Blanca Paloma"],
                "correct_answer": '["Chanel", "Rodolfo Chikilicuatre", "Blanca Paloma", "Melody"]'
            },
            
            {
                "topic": "Nuestra infancia",
                "question": "Ordena del MÁS ANTIGUO al MÁS RECIENTE",
                "options": ["Tuenti", "Tamagotchi", "WhatsApp", "PlayStation 2"],
                "correct_answer": '["Tamagotchi", "PlayStation 2", "Tuenti", "WhatsApp"]'
            },
            
            {
                "topic": "Cantantes",
                "question": "Ordena a estos artistas de MENOR a MAYOR edad",
                "options": ["C. Tangana", "Bad Gyal", "Omar Montes", "Lola Índigo"],
                "correct_answer": '["Bad Gyal", "Lola Índigo", "C. Tangana", "Omar Montes"]'
            },
            
            
            {
                "topic": "Random",
                "question": "Ordena de MENOR a MAYOR cantidad",
                "options": ["Huesos de un adulto", "Teclas de un piano", "Países en la ONU", "Elementos de la tabla periodica"],
                "correct_answer": '[ "Teclas de un piano","Elementos de la tabla periodica" ,"Países en la ONU", "Huesos de un adulto"]'
            },
        ]
    },
       
  

    # ─────────────────────────────────────────────────────────────────────────
    # JUEGO 2: ¿Qué prefieres?
    # ─────────────────────────────────────────────────────────────────────────
    {
        "title": "🤔 ¿Qué prefieres?",
        "rounds": [
            
             {"topic": "Tecnología",
             "question": "¿Qué prefieres?",
             "options": [
                 "Vivir siempre con un 5% de batería",
                 "Tener internet solo cuando estás de pie a la pata coja"
             ],
             "correct_answer": None},
            
   {"topic": "Cine",
             "question": "¿Qué prefieres?",
             "options": [
                 "Que te hagan spoiler de todo lo que empieces",
                 "No poder ver nunca el último capítulo de ninguna serie"
             ],
             "correct_answer": None},
            
            {"topic": "Compartir es vivir",
             "question": "¿Qué prefieres?",
             "options": [
                 "Un compañero que nunca limpia",
                 "Un compañero que todos los dias lleva gente al piso"
             ],
             "correct_answer": None},
            
                  {"topic": "Comida",
             "question": "¿Qué prefieres?",
             "options": [
                 "Quemarte la lengua con el primer bocado de todas las comidas",
                 "Solo poder comer comida fría"
             ],
             "correct_answer": None},
            
            {"topic": "¡Que Vergüenza!",
             "question": "¿Qué prefieres?",
             "options": [
                 "Que se te rompa el pantalón en mitad de una boda",
                 "Ir a una fiesta disfrazado y que nadie más lo esté"
             ],
             "correct_answer": None},
            
            {"topic": "Fiesta",
             "question": "¿Qué prefieres?",
             "options": [
                 "Irte siempre a casa a las 12",
                 "Irte siempre media hora después de que todos se vayan"
             ],
             "correct_answer": None},
            
            
            {   "topic": "Random",
                "question": "¿Qué prefieres?",
                "options": [
                    "Pelearte con 100 caballos del tamaño de un pato",
                    "Pelearte con un pato del tamaño de un caballo"
                ],
                "correct_answer": None},

        ],
    },

    # ─────────────────────────────────────────────────────────────────────────
    # JUEGO 3: ¿Quién se acerca más?
    # ─────────────────────────────────────────────────────────────────────────
    {
        "title": "🎯 ¿Quién se acerca más?",
        "rounds": [
            
    {"topic": "Espacio Exterior",
     "question": "¿Cuántas personas han pisado la Luna?",
     "options": [], "correct_answer": "12"},
            
    {"topic": "Techo del mundo",
     "question": "¿Cuánto mide el Everest? (Metros)",
     "options": [], "correct_answer": "8848"},
            
    {"topic": "Sol y playa",
     "question": "¿Cuántas provincias de España tienen costa?",
     "options": [], "correct_answer": "22"},
            
    {"topic": "Haz tu apuesta",
     "question": "¿Cuánto suman todos los números de una ruleta?",
     "options": [], "correct_answer": "666"},
            
    {"topic": "Gran pantalla",
     "question": "¿En qué año se estrenó la película Titanic?",
     "options": [], "correct_answer": "1997"},
            
            {   "topic": "Religión",
                "question": "¿Que porcentaje de los españoles son católicos?",
                "options": [],
                "correct_answer": "56"},
            
           

        ],
    }
]

AVATARS = [
    "🦁", "🐸", "🦊", "🐺", "🦄", "🐲", "🦅", "🐬", "🦋",
    "👨‍🍳", "👮‍♀️", "👼", "🕵️‍♂️", "👨‍🌾", "👩‍🏭", "🧑‍🚒", "👰", "🧙‍♂️", "🧛", "🧜‍♀️", "💁‍♂️",
    "💁‍♀️", "🤹", "🏃‍♂️‍➡️", "🏄‍♀️", "🏋️‍♀️", "🚵‍♀️", "🤸‍♀️", "⛹️‍♀️", "⛹️‍♂️", "🤽‍♀️", "🛀", "👩‍🦽"
]
