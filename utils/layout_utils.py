def zone_words(words,image_height):
    """
    Assigns each word to a document zone using vertical position.

    Zones:
        - header: top 25%
        - body: middle 50%
        - footer: bottom 25%
    """
    zoned_output={
        "header":[],
        "body":[],
        "footer":[]
    }
    for w in words:
        y_center=(w["bbox"][1]+w["bbox"][3])/2
        relative_y=y_center/image_height
        if relative_y<=0.25:
            zoned_output["header"].append(w)
        elif relative_y<=0.75:
            zoned_output["body"].append(w)
        else:
            zoned_output["footer"].append(w)
    return zoned_output