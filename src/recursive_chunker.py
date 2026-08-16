def recursive_split(text,chunk_size=500,overlap_size=100):


    separators=[
        #paragraph
        "\n\n",
        #line
        "\n",
        #sentence
        ".",
        #words 
        " ",
        #characters :)
        ""
    ]

    def split_text(text,seperator_index):

        # if the text is already small then directly use it as a chunk
        if len(text)<=chunk_size:
            return[text]


        # if we have no more separators
        if seperator_index>=len(separators):
            return [text[i:i+chunk_size ]     for i in range(0,len(text),chunk_size)    ]
        seperator=separators[seperator_index]


        # splitting using separators
        pieces  = text.split(seperator)

        chunks=[]
        current_chunk=""

        for piece in pieces:
            if not  piece:
                continue
            if len(current_chunk)+len(piece)+len(seperator  )<=chunk_size:
                if current_chunk:
                    current_chunk+=seperator
                current_chunk+=piece    
            else:
                if current_chunk:
                    chunks.append(current_chunk)

                #   if the piece is too large then recursively  split it using  a smaller seperator

                if len(piece)> chunk_size:
                    smaller_chunks= split_text(piece,seperator_index+1)
                    chunks.extend(smaller_chunks)
                    current_chunk=""
                else:
                    current_chunk=piece


        if current_chunk:
            chunks.append(current_chunk)


        return chunks

    chunks=split_text(text,0)
    final_chunks=[]
    for i,  chunk in enumerate(chunks):
        if i==0:
            final_chunks.append(chunk)
            continue    
        previous_chunk= chunks[i-1]
        overlap_text=previous_chunk[-overlap_size:]
        combined=overlap_text+" "+chunk
        final_chunks.append(combined)
    return final_chunks



