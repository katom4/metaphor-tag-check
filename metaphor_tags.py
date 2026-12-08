"""Tag conversion extracted from Fuoli et al. (2026), Scripts/util/evaluation.py."""

def do_tokenize(text):
    text=text.replace(">","> ")
    text=text.replace("<"," <")
    tokens=text.split()
    return tokens

def xml_to_bin(xml,tag_name):

    tokens=do_tokenize(xml)

    y_bin=[]
    y_bin_ref=[]

    tag_switch=0
    start_tag=f"<{tag_name}>"
    end_tag=f"</{tag_name}>"

    for token in tokens:
        if(start_tag in token):
            tag_switch=1
            continue
        if(end_tag in token):
            tag_switch=0
            continue
        y_bin.append(tag_switch)
        y_bin_ref.append(token)

    return y_bin,y_bin_ref
