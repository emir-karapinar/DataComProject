def get_control_info(data, method):
    if method == "PARITY_EVEN":
        return calculate_parity(data, 'even')
    elif method == "PARITY_ODD":
        return calculate_parity(data, 'odd')
    elif method == "2D_PARITY":
        return calculate_2d_parity(data)
    elif method == "CRC32":
        return calculate_crc16(data)
    elif method == "HAMMING":
        return calculate_hamming(data)
    elif method == "CHECKSUM":
        return calculate_internet_checksum(data)
    return "0000"


def calculate_parity(data, type='even'):
    total_ones = 0
    for char in data:
        bin_str = format(ord(char), '08b')
        total_ones += bin_str.count('1')

    if type == 'even':
        return '1' if total_ones % 2 != 0 else '0'
    else:
        return '0' if total_ones % 2 != 0 else '1'


def calculate_2d_parity(data, cols=8):
    if not data: return "0"

    rows = []
    for i in range(0, len(data), cols):
        chunk = data[i:i + cols]
        if len(chunk) < cols:
            chunk = chunk.ljust(cols, ' ')
        rows.append(chunk)

    row_parities = ""
    for row in rows:
        ones = 0
        for char in row:
            ones += format(ord(char), '08b').count('1')
        row_parities += '1' if ones % 2 != 0 else '0'

    col_parities = ""
    for c in range(cols):
        col_ones = 0
        for r in range(len(rows)):
            char_code = ord(rows[r][c])
            col_ones += format(char_code, '08b').count('1')
        col_parities += '1' if col_ones % 2 != 0 else '0'

    binary_result = row_parities + col_parities
    try:
        return f"{int(binary_result, 2):X}"
    except:
        return "0"


def calculate_crc16(data):
    data_bytes = data.encode('utf-8')
    crc = 0xFFFF
    polynomial = 0x1021

    for byte in data_bytes:
        crc ^= (byte << 8)
        for _ in range(8):
            if crc & 0x8000:
                crc = (crc << 1) ^ polynomial
            else:
                crc = crc << 1
            crc &= 0xFFFF

    return format(crc, '04X')


def calculate_hamming(data):
    hex_output = ""

    for char in data:
        ascii_val = ord(char)
        high_nibble = (ascii_val >> 4) & 0x0F
        low_nibble = ascii_val & 0x0F

        p_high = _calc_nibble_parity(high_nibble)
        p_low = _calc_nibble_parity(low_nibble)

        hex_output += f"{p_high:X}{p_low:X}"

    return hex_output


def _calc_nibble_parity(nibble):
    d1 = (nibble >> 3) & 1
    d2 = (nibble >> 2) & 1
    d3 = (nibble >> 1) & 1
    d4 = (nibble) & 1

    p1 = d1 ^ d2 ^ d4
    p2 = d1 ^ d3 ^ d4
    p4 = d2 ^ d3 ^ d4

    parity_chunk = (p4 << 2) | (p2 << 1) | p1
    return parity_chunk


def calculate_internet_checksum(data):
    data_bytes = data.encode('utf-8')
    if len(data_bytes) % 2 == 1:
        data_bytes += b'\x00'

    checksum = 0
    for i in range(0, len(data_bytes), 2):
        word = (data_bytes[i] << 8) + data_bytes[i + 1]
        checksum += word

        while (checksum >> 16) > 0:
            checksum = (checksum & 0xFFFF) + (checksum >> 16)

    checksum = ~checksum & 0xFFFF

    return format(checksum, '04X')

