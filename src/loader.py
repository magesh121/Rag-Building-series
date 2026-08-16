import pymupdf

def load_pdf(file_path):
    document=pymupdf.open(file_path)
    pages=[]
    for page_no , page in enumerate(document):
        text=page.get_text()
        if text.strip():
            pages.append({"text":text,
                          "metadata": {
                                        "source":file_path,
                                        "page":page_no+1
                                        }
                        })
    document.close()
    return pages