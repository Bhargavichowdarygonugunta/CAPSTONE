import spacy

def pos_and_chunk(text):
    nlp = spacy.load("en_core_web_sm")
    doc = nlp(text)
    with open("output.txt", "w") as f:
        f.write("POS Tags:\n")
        for token in doc:
            f.write(f"{token.text}\t{token.pos_}\t{token.tag_}\n")
        f.write("\nNoun Phrases (Chunks):\n")
        for chunk in doc.noun_chunks:
            f.write(f"{chunk.text}\n")

if __name__ == "__main__":
    with open("sample_input.txt", "r") as f:
        text = f.read()
    pos_and_chunk(text)
