def yt_id(uri):
    uri=uri.strip()
    if "watch?v" in uri:
            id = uri.split("watch?v=")[1]
    elif "youtu.be/" in uri:
          id = uri.split("youtu.be/")[1]
    elif "shorts" in uri:
          id = uri.split("shorts=")[1]
    else :
          return None
    id = id[0:11]
    if len(id) == 11:
          return id
    else:
          return None

def validate_quiz(questions):
      good_questions = []
      problems = []
      for number,question in enumerate(question,start=1):
            options = question["option"]
            index = question["correct_index"]
            unique = set(option.strip().lower() for option in options)

            if len(options)!= 4 :
                  problems.append(f"Q{number}: has {len(options)} (expected 4)")
            elif index not in [0,1,2,3]:
                  problems.append(f"{number}: correct_index {index} is out of range")
            elif len(unique) < 4 :
                  problems.append(f"{number} duplicate options")
            else:
                  good_questions.append(question)
            return good_questions.problems
