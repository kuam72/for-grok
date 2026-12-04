"""What flows between the parts of each product, for its block diagram. {product: [(from, to, kind)]}, kind one of
diagram.KINDS; from and to are parts of the product, or things outside it."""

LINKS = {
    "智能手机": [
        ("充电器", "电池与电源管理", "电能"),
        ("电池与电源管理", "处理器芯片（SoC）", "电能"),
        ("电池与电源管理", "显示与触控", "电能"),
        ("传感器", "处理器芯片（SoC）", "信号"),
        ("摄像头", "处理器芯片（SoC）", "数据"),
        ("音频", "处理器芯片（SoC）", "数据"),
        ("处理器芯片（SoC）", "音频", "数据"),
        ("无线通信", "处理器芯片（SoC）", "数据"),
        ("处理器芯片（SoC）", "无线通信", "数据"),
        ("操作系统与软件", "处理器芯片（SoC）", "数据"),
        ("处理器芯片（SoC）", "显示与触控", "数据"),
        ("显示与触控", "处理器芯片（SoC）", "信号"),
        ("处理器芯片（SoC）", "结构与散热", "热"),
        ("显示与触控", "使用者", "光"),
        ("使用者", "显示与触控", "力"),
        ("基站与卫星", "无线通信", "信号"),
    ],
}
