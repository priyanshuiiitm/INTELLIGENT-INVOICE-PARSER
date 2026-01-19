import re
def extract_dealer_name(header_words):
    lines={}
    for w in header_words:
        y_key=w["bbox"][1]//15
        lines.setdefault(y_key,[]).append(w)
    best_line=None
    best_score=0
    for line_words in lines.values():
        text=" ".join(w["text"] for w in sorted(line_words,key=lambda x:x["bbox"][0]))
    best_line=None
    best_score=0
    for line_words in lines.values():
        text=" ".join(w["text"] for w in sorted(line_words,key=lambda x: x["bbox"][0]))
        score=sum(len(w["text"]) for w in line_words)
        if text.isupper() and score>best_score:
            best_score=score
            best_line=text
    return best_line
def extract_model_and_hp(body_words):
    """
    Finds the row that looks like a model description row,
    then extracts model name and HP from it.
    """
    lines={}
    for w in body_words:
        y_key=w["bbox"][1]//20
        lines.setdefault(y_key,[]).append(w)
    best_line=None
    best_score=0
    for line in lines.values():
        texts=[w["text"] for w in line]
        alpha_count=sum(any(c.isalpha() for c in t) for t in texts)
        digit_count=sum(any(c.isdigit() for c in t) for t in texts)
        if alpha_count>=2 and digit_count>=1:
            score=sum(len(t) for t in texts)
            if score>best_score:
                best_score=score
                best_line=line
    if not best_line:
        return None,None
    model_parts=[]
    hp_value=None
    for w in sorted(best_line,key=lambda x:x["bbox"][0]):
        text=w["text"]
        if any(c.isdigit() for c in text):
            num="".join(c for c in text if c.isdigit())
            if num.isdigit() and 20<=int(num)<=150:
                hp_value=num+" HP"
        else:
            model_parts.append(text)
    model_name=" ".join(model_parts).strip()
    return (
        model_name.upper() if model_name else None,
        hp_value
    )
def extract_amount(words,image_width=None):
    """
    Robust amount extraction with multi-level fallback.
    """
    anchor_keywords=["total","amount","payable","grand","net"]
    for w in words:
        if any(k in w["text"].lower() for k in anchor_keywords):
            x1,y1,x2,yt2=w["bbox"]
            candidates=[]
            for n in words:
                nx1,ny1,nx2,ny2=n["bbox"]
                if abs(ny1 - y1) < 40 and nx1 > x2:
                    cleaned = n["text"].replace(",", "").replace(".", "")
                    if cleaned.isdigit() and len(cleaned) >= 4:
                        candidates.append(cleaned)
            if candidates:
                return f"{int(max(candidates, key=int)):,}"
    numeric_candidates=[]
    for w in words:
        txt=w["text"].replace(",","").replace(".","")
        if txt.isdigit() and len(txt)>=4:
            x1,y1,x2,y2=w["bbox"]
            numeric_candidates.append({
                "value": int(txt),
                "x": x1,
                "y": y1
            })
    if numeric_candidates:
        numeric_candidates.sort(
            key=lambda x: (x["y"], x["x"], x["value"]),
            reverse=True
        )
        return f"{numeric_candidates[0]['value']:,}"
    return None
def extract_fields(zoned_words):
    fields={
        "dealer_name":None,
        "model_name":None,
        "hp":None,
        "amount":None,
        "invoice_no":None,
        "date":None
    }
    header = zoned_words.get("header", [])
    body = zoned_words.get("body", [])
    footer = zoned_words.get("footer", [])
    fields["dealer_name"]=extract_dealer_name(header)
    model,hp=extract_model_and_hp(body)
    fields["model_name"]=model
    fields["hp"]=hp
    fields["amount"]=extract_amount(body+footer)
    header_text=" ".join(w["text"] for w in header).lower()
    inv_match=re.search(r"(invoice|bill|no\.?)\s*[:\-]?\s*(\d+)", header_text)
    if inv_match:
        fields["invoice_no"]=inv_match.group(2)
    date_match=re.search(r"\d{2}[\/\-]\d{2}[\/\-]\d{4}", header_text)
    if date_match:
        fields["date"]=date_match.group()
    return fields
