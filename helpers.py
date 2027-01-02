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