import base64


more_dang_string = '''R2Vub2NpZGUsV2FyIENyaW1lcyxBcGFydGhlaWQsTWFzc2FjcmUsTmFrYmEsRGlz
cGxhY2VtZW50LEh1bWFuaXRhcmlhbiBDcmlzaXMsQmxvY2thZGUsT2NjdXBhdGlvb
ixSZWZ1Z2VlcyxJQ0MsQkRT'''

less_dang_string = '''RnJlZWRvbSBGbG90aWxsYSxSZXNpc3RhbmNlLExpYmVyYXRpb24sRnJlZSBQY
Wxlc3RpbmUsR2F6YSxDZWFzZWZpcmUsUHJvdGVzdCxVTlJXQQ=='''


def decode_string(s):
    decoded_bytes = base64.b64decode(s)
    decoded_string = decoded_bytes.decode("utf-8")
    result = decoded_string.split(',')
    return [t.lower() for t in result]
    

more_dang_list = decode_string(more_dang_string)
less_dang_list = decode_string(less_dang_string)
