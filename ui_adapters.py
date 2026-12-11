"""Per-view x86-64 adapters for Swift strings with shared storage."""
import struct


# Alignment immediately after __TEXT,__eh_frame, in the executable segment.
ADAPTER_START = 0x2D9A8B8
ADAPTER_END = 0x2D9AA38
# Zero padding between the original Mach-O load commands and __text.
CATALOG_ADAPTER_START = 0x2F18
CATALOG_ADAPTER_END = 0x2FF0


def apply_display_adapters(edit, small_string, store_literal):
    cursor = ADAPTER_START
    limit = ADAPTER_END

    def branch(start, end):
        return b"\xE9" + struct.pack("<i", end - start - 5)

    def install(site, original_hex, body):
        nonlocal cursor
        original = bytes.fromhex(original_hex)
        adapter = body(cursor)
        adapter += branch(cursor + len(adapter), site + len(original))
        if cursor + len(adapter) > limit:
            raise ValueError("界面适配指令超过 Intel __TEXT 对齐区")
        edit(cursor, bytes(len(adapter)), adapter)
        edit(site, original, branch(site, cursor).ljust(len(original), b"\x90"))
        cursor += len(adapter)

    def load_small(label, first_opcode, second_opcode):
        utf8 = small_string(label)
        return bytes.fromhex(first_opcode) + utf8[:8] + bytes.fromhex(second_opcode) + utf8[8:]

    # The extension filters pack a lowercase identifier and a display
    # String using the same Swift tag. Keep the identifier stores intact.
    table = bytearray()
    for english, chinese in (
        ("All", "全部"), ("Commands", "命令"), ("Scripts", "脚本"),
        ("Apps", "应用"), ("Quicklinks", "快捷链接"),
    ):
        table += english[:4].encode().ljust(8, b"\0")
        table += small_string(chinese)
    table += bytes(24)
    table_address = store_literal(bytes(table))

    def filter_title(start, comparison, fallback, write_title, write_tag):
        # r11 walks 24-byte records. r10d compares the first four bytes of
        # the still-live English label, and r10 copies each localized limb.
        fallback = bytes.fromhex(fallback)
        writes = bytes.fromhex("4d8b5308 " + write_title + " 4d8b5310 " + write_tag)
        loop_start = bytes.fromhex("458b13 4585d2")  # mov (%r11), %r10d; test %r10d, %r10d
        step = bytes.fromhex("4983c318")  # add $24, %r11
        match = bytes.fromhex(comparison) + bytes((0x74, len(step) + 2))
        loop_size = len(loop_start) + 2 + len(match) + len(step) + 2
        return (
            bytes.fromhex("4c8d1d") + struct.pack("<i", table_address - start - 7)
            + loop_start
            + bytes((0x74, len(match) + len(step) + 2 + len(writes) + 2))
            + match + step + b"\xEB" + struct.pack("b", -loop_size)
            + writes + bytes([0xEB, len(fallback)])
            + fallback
        )

    install(
        0xF42895, "4989740730 4d89740738",
        lambda at: filter_title(at, "4139f2", "4989740730 4d89740738",
                                "4d89540730", "4d89540738"),
    )
    install(
        0xF42A9B, "48898de8feffff 488995f0feffff",
        lambda at: filter_title(at, "4139ca", "48898de8feffff 488995f0feffff",
                                "4c8995e8feffff", "4c8995f0feffff"),
    )

    # These headers load the English 4-byte label from an immediate and
    # borrow its tag from r14. The NSString conversion accepts both limbs.
    for site, english, chinese in ((0xF47346, "Name", "名称"), (0xF47411, "Type", "类型")):
        install(site, "bf" + english.encode().hex() + "4c89f6",
                lambda at: load_small(chinese, "48bf", "48be"))

    # The root search section and the theme-card title share count words
    # with other fields. Only set the translated count where it is written.
    def count(label):
        return struct.pack("<Q", 0x5000000000000000 | len(label.encode()))

    install(0xBA28BE, "498d4602 488945c8",
            lambda at: b"\x48\xB8" + count("欢迎使用 Raycast") + bytes.fromhex("488945c8"))
    install(0xF84A87, "49ffc6 4c897028",
            lambda at: b"\x49\xBE" + count("解锁自定义主题") + bytes.fromhex("4c897028"))
    install(0xED763E, "488b9568ffffff",
            lambda at: b"\x48\xBA" + count("备用退出键"))
    install(0xB31B75, "488bbdc0feffff",
            lambda at: b"\x48\xBF" + count("搜索操作"))

    # The suggestions header shares its original tag with the neighboring
    # code. Supply a new Swift String in rsi:rdx at this call only.
    install(0xBA2D20, "48be5375676765737469 4889df 4c89ea",
            lambda at: load_small("建议", "48be", "48ba") + bytes.fromhex("4889df"))
    install(0xBA2F91, "be41707073 4c89f7 48ba00000000000000e4",
            lambda at: load_small("应用", "48be", "48ba") + bytes.fromhex("4c89f7"))

    # The arrow-key caption shares the tag derivation of the arrow icon.
    # %rcx is the caption tag only. %rax still holds the icon tag.
    arrows = small_string("方向键")
    install(0xEE7220, "488d88483d0000", lambda at: b"\x48\xB9" + arrows[8:])
    edit(0xEE7234, b"\x48\xB8Arrow Ke", b"\x48\xB8" + arrows[:8])

    # Prefix of the interpolated checkbox label. The two following parts
    # carry the key names, including § and Escape.
    use = small_string("用")
    for immediate, tag in ((0xED7316, 0xED731C), (0xED8085, 0xED808B)):
        edit(immediate, b"Use ", use[:4])
        edit(tag, small_string("Use ")[8:], use[8:])

    # Applications passes a lowercase key to the preferences model before
    # writing the visible title to the two stack slots.
    application_slots = "48898550ffffff 48898d58ffffff"
    install(0xEF0EE1, application_slots,
            lambda at: load_small("应用程序", "48b8", "48b9") + bytes.fromhex(application_slots))

    # The privacy badge computes the second limb from a nearby icon name.
    control = small_string("完全掌控")
    edit(0xE92249, b"\x48\xB8Full con", b"\x48\xB8" + control[:8])
    edit(0xE92257, bytes.fromhex("48b8312d3136000000ec 480543453e36"),
         b"\x48\xB8" + control[8:] + bytes.fromhex("660f1f440000"))

    # These built-in catalog labels share or derive their second limb.
    # Keep the sibling labels valid when a previously translated tag is reused.
    edit(0x118DB19, b"\x48\xB8Translat", b"\x48\xB8" + small_string("翻译器")[:8])
    edit(0x67E1DB, b"\x48\xBBSave Qui", b"\x48\xBB" + small_string("保存链接")[:8])
    for title, tag, old_word, immediate, chinese in (
        (0x118DB7B, 0x118DB6A, b"Quicklin", "fc000000", "快捷链接"),
        (0x118DBF4, 0x118DBE3, b"Dictiona", "03070000", "词典"),
    ):
        new = small_string(chinese)
        edit(title, b"\x48\xB8" + old_word, b"\x48\xB8" + new[:8])
        edit(tag, bytes.fromhex("48ba6f720000000000ea 4881c2" + immediate),
             b"\x48\xBA" + new[8:] + bytes.fromhex("0f1f8000000000"))

    # Sensitivity choices already have separate numeric IDs in the table.
    for offset, english, chinese in (
        (0x308CBF0, "Low", "低"), (0x308CC08, "Medium", "中"), (0x308CC20, "High", "高"),
    ):
        edit(offset, small_string(english), small_string(chinese))

    # The AI checkbox initializer derives the identifier length from the
    # caption's length. Preserve the original ASCII identifier exactly.
    install(0xEA81A3, "498d7802 4883ec40",
            lambda at: b"\x48\xBF" + struct.pack("<Q", 0xD000000000000016) + b"\x48\x83\xEC\x40")

    cursor, limit = CATALOG_ADAPTER_START, CATALOG_ADAPTER_END
    # These catalog constructors have finished writing the lowercase
    # identifier. Replace just their two display-title stores.
    for site, stores in (
        (0x69EC00, "48898570ffffff 48898d78ffffff"),
        (0x664B1D, "4b89442f10 4b894c2f18"),
    ):
        install(site, stores, lambda at: (
            b"\x50\x51" + load_small("快捷链接", "48b8", "48b9")
            + bytes.fromhex(stores) + b"\x59\x58"
        ))
    extension_title_stores = "49898fa0020000 498987a8020000"
    install(0x1259A5, extension_title_stores, lambda at: (
        b"\x50\x51" + load_small("快捷链接", "48b9", "48b8")
        + bytes.fromhex(extension_title_stores) + b"\x59\x58"
    ))

    # Only these built-in AI command constructors call the adapter. Their
    # return address selects a display title. The ID, model, prompt and all
    # other constructor arguments remain the original values.
    command_calls = (
        (0x8A2F22, "润色文本"),
        (0x8A3108, "校对文本"),
        (0x8A320D, "简明解释"),
        (0x8A339E, "扩写文本"),
        (0x8A3529, "精简文本"),
        (0x8A372C, "专业语气"),
        (0x8A390F, "友好语气"),
        (0x8A3AE5, "自信语气"),
        (0x8A3C89, "随意语气"),
        (0x8A3E2F, "改写为推文"),
        (0x8A3F2E, "逐步解释"),
        (0x8A4040, "检查代码"),
        (0x8A4150, "总结网页"),
        (0x8A425A, "询问网页"),
    )
    call_base = 0x8A2F00
    original_constructor = 0x1649350
    titles = b"".join(
        struct.pack("<H", site + 5 - call_base) + small_string(title)
        for site, title in command_calls
    ) + bytes(2)
    titles_address = store_literal(titles)
    adapter = bytearray.fromhex("4152 4153 4c8b5c2410")  # save r10/r11; load return address
    adapter += bytes.fromhex("4c8d15") + struct.pack("<i", call_base - cursor - len(adapter) - 7)
    adapter += bytes.fromhex("4d29d3")  # caller offset = return address - call_base
    adapter += bytes.fromhex("4c8d15") + struct.pack("<i", titles_address - cursor - len(adapter) - 7)
    adapter += bytes.fromhex(
        "6641833a00 7414"       # zero record -> use original title
        "66453b1a 7406"         # caller offset matches -> load replacement
        "4983c212 ebed"         # 18-byte record; continue looking
        "498b5202 498b4a0a"     # replace only the two title arguments
        "415b 415a"             # restore r11/r10
    )
    adapter += branch(cursor + len(adapter), original_constructor)
    if cursor + len(adapter) > limit:
        raise ValueError("内置目录适配指令超过 Intel 对齐区")
    edit(cursor, bytes(len(adapter)), bytes(adapter))
    for site, _ in command_calls:
        original = b"\xE8" + struct.pack("<i", original_constructor - site - 5)
        redirect = b"\xE8" + struct.pack("<i", cursor - site - 5)
        edit(site, original, redirect)
    cursor += len(adapter)

    # This right-hand description borrows the original count register used
    # by a different field later. Supply both limbs at the description's use.
    description = small_string("内置命令")
    edit(0x894FFF, bytes.fromhex("4c8d2d2af42602 48b80000000000000080 4909c5"),
         b"\x49\xBD" + description[8:] + b"\x90" * 10)
    install(0x895068, "4d8d4602 4883ec08", lambda at: (
        b"\x49\xB8" + description[:8] + bytes.fromhex("4883ec08")
    ))

    # These complete, standalone Swift getters return a display title.
    # The separate command-ID getters, routes and configuration stay intact.
    for site, literal, english, chinese in (
        (0x2C95E4, 0x2ACB940, "Permission Required", "需要授权"),
        (0x1068E4, 0x2AD16E0, "Create Extension", "创建扩展"),
        (0x106984, 0x2AD3A50, "Manage Extensions", "管理扩展"),
        (0x106A14, 0x2AD39D0, "Import Extension", "导入扩展"),
        (0x106A74, 0x2AD3A90, "Extension Diagnostics", "扩展诊断"),
        (0x1034F4, 0x2AD1E10, "Search Browser Bookmarks", "搜索书签"),
        (0x10A5D4, 0x2AD19E0, "Search Quicklinks", "查快捷链接"),
        (0x10A704, 0x2AD2760, "Import Quicklinks", "导入链接"),
        (0x10A8A4, 0x2AD2780, "Export Quicklinks", "导出链接"),
        (0x10C044, 0x2AD1D70, "Search Screenshots", "搜索截图"),
        (0x10C104, 0x2AD1D90, "Paste Recent Screenshot", "粘贴新截图"),
        (0x105524, 0x2AD2740, "Create Script Command", "新建脚本"),
        (0x10C474, 0x2AD2850, "Search Shortcuts", "搜快捷指令"),
        (0xD8FCC4, 0x2AD3CF0, "Window Management", "窗口管理"),
        (0x3EB344, 0x2AD3CD0, "Raycast Settings", "Raycast 设置"),
    ):
        original = (
            b"\x48\x8D\x05" + struct.pack("<i", literal - 32 - site - 7)
            + bytes.fromhex("48ba0000000000000080 4809c2 48b8")
            + struct.pack("<Q", 0xD000000000000000 | len(english))
        )
        translate = load_small(chinese, "48b8", "48ba")
        edit(site, original, translate.ljust(len(original), b"\x90"))
