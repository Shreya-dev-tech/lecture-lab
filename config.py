MODEL = "gemini-3.5-flash-lite"
LANGUAGES = ["English","Hindi","Hinglish"]
LEVELS = ["Beginner","Intermediate","Advanced"]

NOTES_SCHEMA={
    "type":"object",
    "properties":{
        "title":{"type":"string"},
        "summary":{"type":"string"},
        "chapters":{
            "type":"array",
            "items":{
                "type":"object",
                "properties":{
                    "start":{"type":"string"},
                    "heading":{"type":"string"},
                    "key_points":{
                        "type":"array",
                        "items":{"type":"string"}
                    }
                },
                "required":["start","heading","key_points"]
            }
        },
        "key_terms":{
            "type":"array",
            "items":{
                "type":"object",
                "properties":{
                    "term":{"type":"string"},
                    "defination":{"type":"string"},
                },
                "required":["term","defination"]
            }
        }
    },
    "required":["title","summary","chapters","key_terms"]
}

NOTES_PROMPT=""" Watch this Youtube Lecture Video carefully and create a structured notes for study.
RULES Are :1.Use both what is shown(slides,code,whiteboard)
           2.Split the video into chapters in time order,with the real start time as MM:SS or HH:MM:SS
           3.write 3-6 short key points per chapter
           4.List key terms with one-line defination
           5.write for a {level} audience in {language}
           6.Include only what is in video"""

FLASHCARD_SCHEMA = {
    "type":"object",
    "properties":{
        "cards":{
            "type":"array",
            "items":{
                "type":"object",
                "properties":{
                    "front":{"type":"string"},
                    "back":{"type":"string"},
                },
                "required":["front","back"],
            },
        }
    },
    "required":["cards"]
}

FLASHCARD_PROMPT = """Must ask for {count} flashcards in {language},made from {notes}.
The front is a short question,the back a 1-2 line answer.
Notes : {notes}"""

QUIZ_SCHEMA ={
    "type":"object",
    "properties":{
        "questions":{
            "type":"array",
            "items":{
                "type":"object",
                "properties":{
                    "question":{"type":"string"},
                    "options":{
                        "type":"array",
                        "item":{"type":"string"},
                    },
                    "correct_index":{"type":"integer"},
                    "explanation":{"type":"string"},
                },
                "required":["question","options","correct_idex","explanation"],
            },
        }
    },
    "required":["questions"],
}

QUIZ_PROMPT="""Must ask for {count}--Question Quiz ffrom {notes} in {language},With exactly 4 options,One correct answer,correct_index starting at 0,
believable wrong options and a 1-2 line explanation"""