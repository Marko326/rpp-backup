"""Strict four-gray Game Boy tile codec, shared by source audits."""
from PIL import Image


class ConversionError(ValueError):
    pass


def strict_2bpp(tile_image: Image.Image, width_slots: int) -> bytes:
    """Encode isolated grayscale candidates to exactly the RPP loader window.

    No color conversion is inferred: only the four original GB grays are
    accepted. Check a pixel-exact 2bpp -> RGBA roundtrip before returning.
    """
    rgba = tile_image.convert('RGBA')
    if rgba.width % 8 or rgba.height % 8:
        raise ConversionError('候选图集尺寸必须是 8 的倍数')
    source_columns = rgba.width // 8
    total = source_columns * (rgba.height // 8)
    if total > width_slots:
        raise ConversionError('候选图块数量超过载入窗口')
    color_to_index = {(255,255,255,255):0, (170,170,170,255):1,
                      (85,85,85,255):2, (0,0,0,255):3}
    index_to_color = {v:k for k,v in color_to_index.items()}
    encoded = bytearray()
    pixels = rgba.load()
    for tile in range(total):
        ox, oy = (tile % source_columns)*8, (tile // source_columns)*8
        for row in range(8):
            lo = hi = 0
            for x in range(8):
                sample = pixels[ox+x, oy+row]
                if sample not in color_to_index:
                    raise ConversionError('非 4 阶原始灰度：禁止推断 2bpp 像素编码')
                color = color_to_index[sample]
                lo |= (color & 1) << (7-x)
                hi |= ((color >> 1) & 1) << (7-x)
            encoded.extend((lo, hi))
    if len(encoded) != 16*total:
        raise AssertionError('2bpp 单图块字节数异常')
    for tile in range(total):
        ox, oy = (tile % source_columns)*8, (tile // source_columns)*8
        for row in range(8):
            lo,hi = encoded[tile*16+row*2:tile*16+row*2+2]
            for x in range(8):
                decoded = (lo >> (7-x) & 1) | ((hi >> (7-x) & 1) << 1)
                if pixels[ox+x, oy+row] != index_to_color[decoded]:
                    raise AssertionError('2bpp 编码与 PNG 逐像素回读不一致')
    encoded.extend(bytes(16*(width_slots-total)))
    return bytes(encoded)
