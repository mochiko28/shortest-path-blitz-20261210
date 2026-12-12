def edgeless(data):
  chunks = []
  carry = []
  size = len(data)
  start = 0
  while start < size:
    end = token_end(data, start, min(start + 16384, size), size)
    tokens = carry + data[start:end].split()
    carry = [tokens.pop()] if len(tokens) & 1 else []
    fields = iter(tokens)
    chunks.append(b"".join([b"0\n" if a == b else b"-1\n" for a, b in zip(fields, fields)]))
    del fields, tokens
    start = end
  return b"".join(chunks)

def token_end(data, start, end, size):
  stop = data.rfind(b"\n", start, end) + 1
  if stop > start:
    return stop
  while end < size and data[end] not in b" \t\r\n\v\f":
    end += 1
  return end
