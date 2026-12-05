# Compare three chunking strategies on one structured document.
# PREDICT FIRST: which strategy keeps "Section 4: Hazardous goods" together with its rules?
doc = """# Section 3: Returns
Returns accepted within 30 days. Use the returns form.
# Section 4: Hazardous goods
Hazardous goods need a UN number. Lithium batteries ship by road only. Max 30 kg per parcel.
# Section 5: Claims
Claims need a photo and the delivery note."""
fixed = [doc[i:i+90] for i in range(0, len(doc), 90)]
by_heading = ["#" + part for part in doc.split("#") if part.strip()]
def recursive(text, size=90):
    if len(text) <= size: return [text]
    for sep in ["\n\n", "\n", ". "]:
        if sep in text:
            parts, out, cur = text.split(sep), [], ""
            for p in parts:
                if len(cur) + len(p) + len(sep) > size and cur: out.append(cur); cur = p
                else: cur = cur + sep + p if cur else p
            return out + [cur]
    return [text[:size], text[size:]]
for name, chunks in [("fixed", fixed), ("recursive", recursive(doc)), ("by_heading", by_heading)]:
    print(f"\n{name} ({len(chunks)} chunks)")
    for c in chunks: print("  |", c.replace("\n", " / ")[:100])
# Rule of thumb: structured docs -> by heading; prose -> recursive; tables -> per row/section (Week 15).
