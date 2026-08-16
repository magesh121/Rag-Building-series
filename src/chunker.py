def chunk_text(text,chunk_size=500,overlap_size=100):
        chunks=[]
        start=0
        while start<len(text):
            end=start+chunk_size
            chunk=text[start:end]
            if chunk.strip():
                chunks.append(chunk)
            start+=chunk_size-overlap_size
        return chunks