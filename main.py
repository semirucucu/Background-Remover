from rembg import remove

with open('zincap.jpg', 'rb') as i:
    with open('zincap_output.png', 'wb') as o:
        input = i.read()
        output = remove(input)
        o.write(output)