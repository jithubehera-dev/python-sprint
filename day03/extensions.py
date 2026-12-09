def get_media_type(filename):
    file = filename.strip().lower()
    if file.endswith(".gif"):
        return "image/gif"
    elif file.endswith(".jpg") or file.endswith(".jpeg"):
        return "image/jpeg"
    elif file.endswith(".png"):
        return "image/png"
    elif file.endswith(".pdf"):
        return "application/pdf"
    elif file.endswith(".txt"):
        return "text/plain"
    elif file.endswith(".zip"):
        return "application/zip"
    else:
        return "application/octet-stream"

#print(get_media_type("photo.jpeg"))

assert get_media_types("cat.GIF") == "image/gif"
assert get_media_types("photo.jpeg") == "image/jpeg"
assert get_media_types("document.PDF") == "application/pdf"
assert get_media_types("archive.tqr.gz") == "appilcation/octate-stream"
