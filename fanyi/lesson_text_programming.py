"""Built-in lesson texts: 算法与编程."""

TEXTS = {
    "算法与编程": {
        "计算机怎样执行程序": """## 从厨房说起

想象一个厨房：冰箱里存着食材和菜谱，台面上摆着正在用的东西，厨师照着菜谱一步一步地做。计算机里也有这三样：

- **硬盘**（包括固态硬盘 SSD）像冰箱：容量大，断电后内容还在。程序文件、照片、文档都存在这里，但读写比较慢。
- **内存**（RAM）像台面：容量小得多，速度快得多，一断电就清空。程序要运行，先要从硬盘读进内存。
- **处理器**（CPU）像厨师：真正干活的部件。它从内存里取出一条指令，执行，再取下一条，每秒能执行几十亿条。

<svg viewBox="0 0 600 210" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<defs><marker id="c1" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#1d2a25"/></marker></defs>
<text x="300" y="24" text-anchor="middle" fill="#1d2a25">运行程序时，数据在三者之间流动</text>
<rect x="30" y="70" width="150" height="70" rx="8" fill="#eaf1fb" stroke="#3a7bd5" stroke-width="2"/>
<rect x="225" y="70" width="150" height="70" rx="8" fill="#e9f5ee" stroke="#2f8f5b" stroke-width="2"/>
<rect x="420" y="70" width="150" height="70" rx="8" fill="#fbeeec" stroke="#d0453a" stroke-width="2"/>
<text x="105" y="111" text-anchor="middle" font-size="16" fill="#1d2a25">硬盘</text>
<text x="300" y="111" text-anchor="middle" font-size="16" fill="#1d2a25">内存</text>
<text x="495" y="111" text-anchor="middle" font-size="16" fill="#1d2a25">处理器 CPU</text>
<line x1="182" y1="105" x2="222" y2="105" stroke="#1d2a25" stroke-width="2" marker-end="url(#c1)"/>
<text x="202" y="60" text-anchor="middle" fill="#3a7bd5">读入程序</text>
<line x1="377" y1="92" x2="417" y2="92" stroke="#1d2a25" stroke-width="2" marker-end="url(#c1)"/>
<line x1="418" y1="120" x2="378" y2="120" stroke="#1d2a25" stroke-width="2" marker-end="url(#c1)"/>
<text x="398" y="60" text-anchor="middle" fill="#d0453a">取指令 / 写结果</text>
<text x="105" y="168" text-anchor="middle" fill="#1d2a25">像冰箱：大、较慢</text>
<text x="105" y="190" text-anchor="middle" fill="#1d2a25">断电后内容还在</text>
<text x="300" y="168" text-anchor="middle" fill="#1d2a25">像台面：小、很快</text>
<text x="300" y="190" text-anchor="middle" fill="#1d2a25">断电就清空</text>
<text x="495" y="168" text-anchor="middle" fill="#1d2a25">像厨师：执行指令</text>
<text x="495" y="190" text-anchor="middle" fill="#1d2a25">每秒几十亿条</text>
</svg>

## 程序就是一条条指令

处理器会做的事其实都很简单：把两个数相加，比较两个数的大小，把一个数从内存的一处搬到另一处，根据比较的结果跳到别的指令去执行……每一件叫一条**指令**。程序就是按顺序排好的一长串指令。

处理器并不懂“计算工资”或“播放音乐”，它只是飞快地执行这些小步骤，快到让人觉得它很聪明。指令在处理器眼里是一串 0 和 1，叫**机器码**。人很难直接写机器码，于是有了编程语言。

## 源代码怎样变成机器能执行的东西

我们用 Python 写下的文字叫**源代码**，例如 `print("你好")`。它是给人看的，处理器看不懂，需要翻译。翻译有两种方式：

- **编译**：编译器一次把整个程序翻译成机器码，得到一个可执行文件，以后直接运行它。C、Go 等语言这样做。
- **解释**：解释器边读边执行。Python 属于这一类：解释器先把源代码转成一种叫**字节码**的中间形式，再一条条执行。

<svg viewBox="0 0 600 195" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<defs><marker id="c2" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#1d2a25"/></marker></defs>
<text x="20" y="28" fill="#2f8f5b">解释型（如 Python）：每次运行都边翻译边执行</text>
<g fill="#ffffff" stroke="#2f8f5b" stroke-width="2"><rect x="20" y="42" width="110" height="40" rx="6"/><rect x="170" y="42" width="110" height="40" rx="6"/><rect x="320" y="42" width="110" height="40" rx="6"/><rect x="470" y="42" width="110" height="40" rx="6"/></g>
<g fill="#1d2a25" text-anchor="middle"><text x="75" y="67">hello.py</text><text x="225" y="67">Python 解释器</text><text x="375" y="67">字节码</text><text x="525" y="67">逐条执行</text></g>
<text x="20" y="122" fill="#3a7bd5">编译型（如 C）：先整体翻译一次，以后直接运行</text>
<g fill="#ffffff" stroke="#3a7bd5" stroke-width="2"><rect x="20" y="136" width="110" height="40" rx="6"/><rect x="170" y="136" width="110" height="40" rx="6"/><rect x="320" y="136" width="110" height="40" rx="6"/><rect x="470" y="136" width="110" height="40" rx="6"/></g>
<g fill="#1d2a25" text-anchor="middle"><text x="75" y="161">hello.c</text><text x="225" y="161">编译器</text><text x="375" y="161">机器码文件</text><text x="525" y="161">直接运行</text></g>
<g stroke="#1d2a25" stroke-width="2" marker-end="url(#c2)"><line x1="132" y1="62" x2="167" y2="62"/><line x1="282" y1="62" x2="317" y2="62"/><line x1="432" y1="62" x2="467" y2="62"/><line x1="132" y1="156" x2="167" y2="156"/><line x1="282" y1="156" x2="317" y2="156"/><line x1="432" y1="156" x2="467" y2="156"/></g>
</svg>

对初学者来说，记住一条线就够了：写好 `.py` 文件 → 交给 Python 解释器 → 解释器让处理器去执行。

## 安装并运行第一个 Python 程序

1. **安装**：到 python.org 下载 Python 3 的安装包。Windows 上安装时勾选“Add python.exe to PATH”。macOS 和 Linux 常常已经自带，没有的话用系统的软件管理器安装。
2. **检查**：打开终端（Windows 上叫“命令提示符”或 PowerShell），输入 `python --version` 回车，看到 `Python 3.12.4` 之类的版本号就成功了。有的系统要输入 `python3`。
3. **写程序**：用文本编辑器（推荐 VS Code）新建文件 `hello.py`，写入两行：

```python
print("你好，世界！")
print("1 + 1 =", 1 + 1)
```

4. **运行**：在终端里进入文件所在的文件夹，输入 `python hello.py` 回车，屏幕上显示：

```text
你好，世界！
1 + 1 = 2
```

`print` 是 Python 自带的功能，把括号里的内容显示到屏幕上。引号里的文字原样显示；`1 + 1` 没有引号，先算出 2 再显示；逗号隔开的几项之间自动加一个空格。

在终端里只输入 `python` 会进入**交互模式**，看到 `>>>` 提示符后输入一行代码，马上看到结果，适合试验；输入 `exit()` 退出。

## 常见错误

- **用 Word 写代码**：会混进格式。要用纯文本编辑器，文件名以 `.py` 结尾。
- **中文标点**：`print（“你好”）` 用了中文括号和引号，会报 SyntaxError（语法错误）。代码里的符号必须是英文半角，只有引号里面的文字可以是中文。
- **大小写**：`Print` 和 `print` 是两个不同的名字，Python 区分大小写。
- **在 `>>>` 后面输入 `python hello.py`**：这条命令属于终端，不属于 Python，要先 `exit()` 退出交互模式。
- **找不到文件**：终端当前所在的文件夹里没有 hello.py，先用 `cd 文件夹路径` 进去。

### 自测

1. 关机再开机后，内存里的内容和硬盘里的文件，哪个还在？
2. 处理器直接执行的是 Python 源代码吗？
3. `print("2 + 3")` 和 `print(2 + 3)` 分别显示什么？

答案：1. 硬盘里的文件还在，内存已被清空。2. 不是。源代码先由解释器转成字节码，处理器执行的是解释器本身的机器指令。3. 前者显示 2 + 3（引号里原样显示），后者显示 5。
""",
        "变量与数据类型": """## 贴了名字的盒子

去超市存包，柜子上有号码，凭号码取回东西。程序里也要把数据存起来，过一会儿再用，存放的地方就是**变量**。可以把变量想成一个贴了名字标签的盒子：

```python
age = 18
age = age + 1
print(age)
```

第一行把 18 放进贴着 `age` 标签的盒子。这里的 `=` 不是数学里的“相等”，而是**赋值**：把右边算出的值放进左边的名字里。所以第二行是合法的：先取出 18，加 1 得 19，再放回 `age`，旧值被替换。最后打印 19。

<svg viewBox="0 0 600 200" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<text x="300" y="22" text-anchor="middle" fill="#1d2a25">每个盒子有名字（标签）、内容（值）和类型</text>
<g fill="#fdf3e3" stroke="#d08a1d" stroke-width="1.5"><rect x="45" y="40" width="80" height="24" rx="4"/><rect x="190" y="40" width="80" height="24" rx="4"/><rect x="335" y="40" width="80" height="24" rx="4"/><rect x="470" y="40" width="100" height="24" rx="4"/></g>
<g fill="#1d2a25" text-anchor="middle"><text x="85" y="57">age</text><text x="230" y="57">price</text><text x="375" y="57">name</text><text x="520" y="57">is_student</text></g>
<g fill="#ffffff" stroke="#1d2a25" stroke-width="2"><rect x="30" y="68" width="110" height="60" rx="4"/><rect x="175" y="68" width="110" height="60" rx="4"/><rect x="320" y="68" width="110" height="60" rx="4"/><rect x="465" y="68" width="110" height="60" rx="4"/></g>
<g font-size="16" text-anchor="middle"><text x="85" y="104" fill="#3a7bd5">18</text><text x="230" y="104" fill="#2f8f5b">3.5</text><text x="375" y="104" fill="#d0453a">"小明"</text><text x="520" y="104" fill="#d08a1d">True</text></g>
<g fill="#1d2a25" text-anchor="middle"><text x="85" y="152">int 整数</text><text x="230" y="152">float 小数</text><text x="375" y="152">str 字符串</text><text x="520" y="152">bool 布尔值</text></g>
<text x="300" y="186" text-anchor="middle" fill="#1d2a25">age = 18：把 18 放进贴着 age 标签的盒子</text>
</svg>

变量名的规则：由字母、数字、下划线组成，不能以数字开头，区分大小写，不能用 `if`、`for` 这类 Python 自己的关键字。名字要说明用途，`price` 比 `p` 好懂。

## 四种基本数据类型

- **整数 int**：`18`、`-3`、`0`。Python 的整数可以任意大。
- **小数 float**（浮点数）：`3.5`、`-0.25`、`1e6`（即 1000000.0）。小数在计算机里有微小的误差，`0.1 + 0.2` 显示为 `0.30000000000000004`。
- **字符串 str**：用单引号或双引号括起来的文字，`"小明"`、`'hello'`。注意 `"18"` 是两个字符组成的字符串，不是数。
- **布尔值 bool**：只有 `True` 和 `False` 两个值，表示“是”和“否”，首字母必须大写。

`type()` 可以查看一个值的类型：

```python
print(type(18), type(3.5), type("18"), type(True))
print(7 // 2, 7 % 2, 2 ** 10)
```

第一行显示 `<class 'int'> <class 'float'> <class 'str'> <class 'bool'>`。第二行是三种常用运算：`//` 是整除（商取整数部分），`%` 是取余数，`**` 是乘方，结果为 `3 1 1024`。

## 类型转换

不同类型不能随便混在一起算。`"18" + 1` 会报 TypeError，因为 Python 不知道你是想拼接文字还是做加法。这时要明确地转换：

- `int("42")` 得到整数 42；`float("3.5")` 得到小数 3.5；`str(42)` 得到字符串 `"42"`。
- `int(3.9)` 得到 3：直接去掉小数部分，**不是四舍五入**；要四舍五入用 `round(3.9)`，得 4。
- `int("3.5")` 会报 ValueError，因为 `"3.5"` 不是整数的写法，要先 `float("3.5")`。

## 输入和输出

`print()` 负责输出，`input()` 负责输入。`input("提示文字")` 先显示提示，等用户输入一行并按回车，然后把这一行**作为字符串**交回来：

```python
name = input("你叫什么名字？")
age = int(input("你几岁？"))
print("你好，", name)
print("明年你就", age + 1, "岁了")
```

用户输入“小明”和“18”时，屏幕显示“你好， 小明”和“明年你就 19 岁了”。第二行把 `input()` 的结果套进 `int()`，变成整数后才能加 1。

## 常见错误

- 忘了转换：`input()` 读进来的永远是字符串，`"18" + 1` 报 TypeError。
- 变量还没赋值就使用：报 NameError，常常是名字拼错了，比如 `Age` 和 `age`。
- 把 `True` 写成 `true`：Python 不认识，也报 NameError。
- 以为 `int(2.99)` 是 3：其实是 2。

### 自测

1. 执行 `x = 5` 和 `x = x * 2` 之后，x 是多少？
2. `int(7.8)` 和 `round(7.8)` 各得多少？
3. `type("3.0")` 是什么类型？

答案：1. 10。2. 7 和 8。3. str，有引号就是字符串。
""",
        "判断": """## 生活里到处是“如果”

“如果下雨，就带伞；否则戴帽子。”“如果年满 18 岁，可以考驾照。”程序也要根据情况走不同的路，这就是**判断**（也叫分支）。

## if、elif、else

```python
temperature = 31
if temperature >= 30:
    print("很热，多喝水")
elif temperature >= 20:
    print("天气舒服")
else:
    print("有点冷，加件衣服")
```

- `if` 后面跟一个条件和冒号，条件成立时执行下面**缩进**的几行。缩进通常是 4 个空格，Python 靠缩进判断哪些代码属于这个分支。
- `elif`（else if 的缩写）是“前面的条件都不成立时，再看这一条”，可以有任意多个。
- `else` 是“以上都不成立”，后面不写条件。
- 从上往下检查，**只执行第一个成立的分支**，其余全部跳过。上面的程序只打印“很热，多喝水”，虽然 31 >= 20 也成立。

## 比较运算和逻辑运算

条件的结果是上一课的布尔值 True 或 False。

- 比较：`==` 等于，`!=` 不等于，`>`、`<`、`>=`、`<=`。注意判断相等是两个等号，一个等号是赋值。
- 逻辑：`and` 两边都成立才成立；`or` 有一边成立就成立；`not` 把真变假、假变真。
- 区间可以连写：`60 <= score < 90` 等价于 `score >= 60 and score < 90`。

```python
age = 16
with_parent = True
print(age >= 18 or with_parent)
print(not with_parent)
print(10 <= age < 20)
```

依次打印 `True`、`False`、`True`。没有括号时 `not` 先算，然后 `and`，最后 `or`；拿不准就加括号。

## 嵌套

分支里面还可以再写分支，缩进再深一层：

```python
has_ticket = True
age = 15
if has_ticket:
    if age >= 18:
        print("请进")
    else:
        print("未成年人需家长陪同")
else:
    print("请先买票")
```

先看有没有票，有票再看年龄，打印“未成年人需家长陪同”。嵌套超过三层就很难读了，常常可以用 `and` 把条件合并。

## 小程序：判断成绩等级

规则：先检查分数是否在 0 到 100 之间；合法的话，85 分及以上为“优秀”，75 到 84 为“良好”，60 到 74 为“及格”，60 以下“不及格”。

```python
score = 83
if score < 0 or score > 100:
    print("分数不合法")
else:
    if score >= 85:
        level = "优秀"
    elif score >= 75:
        level = "良好"
    elif score >= 60:
        level = "及格"
    else:
        level = "不及格"
    print(score, "分是", level)
```

输出 `83 分是 良好`。条件从高往低排列，每个 elif 只需要写下限，因为能走到它，说明上面的条件都不成立，上限已经自动满足了。

<svg viewBox="0 0 600 350" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<defs><marker id="p3" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#1d2a25"/></marker></defs>
<g fill="#eaf1fb" stroke="#3a7bd5" stroke-width="2"><polygon points="170,32 270,60 170,88 70,60"/><polygon points="170,122 270,150 170,178 70,150"/><polygon points="170,212 270,240 170,268 70,240"/></g>
<g fill="#1d2a25" text-anchor="middle"><text x="170" y="65">score >= 85 ?</text><text x="170" y="155">score >= 75 ?</text><text x="170" y="245">score >= 60 ?</text></g>
<g fill="#e9f5ee" stroke="#2f8f5b" stroke-width="2"><rect x="330" y="42" width="110" height="36" rx="6"/><rect x="330" y="132" width="110" height="36" rx="6"/><rect x="330" y="222" width="110" height="36" rx="6"/></g>
<rect x="115" y="300" width="110" height="36" rx="6" fill="#fbeeec" stroke="#d0453a" stroke-width="2"/>
<g fill="#1d2a25" text-anchor="middle"><text x="385" y="65">优秀</text><text x="385" y="155">良好</text><text x="385" y="245">及格</text><text x="170" y="323">不及格</text></g>
<g stroke="#1d2a25" stroke-width="2" marker-end="url(#p3)"><line x1="270" y1="60" x2="327" y2="60"/><line x1="270" y1="150" x2="327" y2="150"/><line x1="270" y1="240" x2="327" y2="240"/><line x1="170" y1="88" x2="170" y2="119"/><line x1="170" y1="178" x2="170" y2="209"/><line x1="170" y1="268" x2="170" y2="297"/></g>
<g fill="#2f8f5b"><text x="290" y="52">是</text><text x="290" y="142">是</text><text x="290" y="232">是</text></g>
<g fill="#d0453a"><text x="178" y="108">否</text><text x="178" y="198">否</text><text x="178" y="288">否</text></g>
<g fill="#1d2a25"><text x="465" y="140">从上往下检查，</text><text x="465" y="162">第一个成立的</text><text x="465" y="184">条件才生效，</text><text x="465" y="206">只走一条路。</text></g>
</svg>

## 常见错误

- 把 `==` 写成 `=`：`if score = 60:` 报 SyntaxError。
- 忘了冒号，或者缩进不一致（有的 4 格有的 2 格）：报 SyntaxError 或 IndentationError。
- `if x == 1 or 2:` 永远成立，因为它被理解成 `(x == 1) or 2`，而 2 算作真。要写 `x == 1 or x == 2`。
- 条件顺序反了：先写 `score >= 60`，85 分也会被判成“及格”。

### 自测

1. `x = 7`，`x > 5 and x % 2 == 0` 的值是什么？
2. 上面的成绩程序里，score = 60 输出什么？score = 101 呢？
3. `not (3 > 2)` 等于什么？

答案：1. False，7 是奇数，后半句不成立。2. “60 分是 及格”；101 打印“分数不合法”。3. False。
""",
        "循环": """## 重复的事交给循环

数 100 个苹果、给全班每人发一份通知、每秒检查一次温度，都是“同一件事做很多遍”。手写 100 行 `print` 太笨，**循环**让一段代码自动重复执行。Python 有两种循环：`for` 和 `while`。

## for 和 range

`for` 用来“对一串东西里的每一个都做一遍”。最常见的一串东西是 `range` 产生的整数：

```python
for i in range(1, 6):
    print("第", i, "次")
```

打印“第 1 次”到“第 5 次”。每一轮，`i` 依次取 1、2、3、4、5，然后执行缩进的循环体。range 的三种写法：

- `range(5)`：0、1、2、3、4，从 0 开始，共 5 个。
- `range(1, 6)`：1 到 5，**不含右端点 6**。
- `range(0, 10, 3)`：0、3、6、9，第三个数是步长；`range(5, 0, -1)` 是 5、4、3、2、1。

<svg viewBox="0 0 600 220" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<text x="20" y="30" fill="#1d2a25">range(1, 6)：从 1 开始，到 6 之前停</text>
<g stroke="#1d2a25" stroke-width="1.5" fill="#ffffff"><rect x="40" y="44" width="44" height="40"/><rect x="84" y="44" width="44" height="40"/><rect x="128" y="44" width="44" height="40"/><rect x="172" y="44" width="44" height="40"/><rect x="216" y="44" width="44" height="40"/><rect x="260" y="44" width="44" height="40"/><rect x="304" y="44" width="44" height="40"/><rect x="348" y="44" width="44" height="40"/><rect x="392" y="44" width="44" height="40"/><rect x="436" y="44" width="44" height="40"/></g>
<g fill="#2f8f5b" fill-opacity="0.3"><rect x="84" y="44" width="44" height="40"/><rect x="128" y="44" width="44" height="40"/><rect x="172" y="44" width="44" height="40"/><rect x="216" y="44" width="44" height="40"/><rect x="260" y="44" width="44" height="40"/></g>
<rect x="304" y="44" width="44" height="40" fill="none" stroke="#d0453a" stroke-width="3" stroke-dasharray="5,3"/>
<g fill="#1d2a25" text-anchor="middle" font-size="15"><text x="62" y="70">0</text><text x="106" y="70">1</text><text x="150" y="70">2</text><text x="194" y="70">3</text><text x="238" y="70">4</text><text x="282" y="70">5</text><text x="326" y="70">6</text><text x="370" y="70">7</text><text x="414" y="70">8</text><text x="458" y="70">9</text></g>
<text x="358" y="104" fill="#d0453a">6 不取</text>
<text x="190" y="104" text-anchor="middle" fill="#2f8f5b">取 5 个：1 2 3 4 5</text>
<text x="20" y="140" fill="#1d2a25">range(0, 10, 3)：步长 3，每次跳 3 格</text>
<g stroke="#1d2a25" stroke-width="1.5" fill="#ffffff"><rect x="40" y="154" width="44" height="40"/><rect x="84" y="154" width="44" height="40"/><rect x="128" y="154" width="44" height="40"/><rect x="172" y="154" width="44" height="40"/><rect x="216" y="154" width="44" height="40"/><rect x="260" y="154" width="44" height="40"/><rect x="304" y="154" width="44" height="40"/><rect x="348" y="154" width="44" height="40"/><rect x="392" y="154" width="44" height="40"/><rect x="436" y="154" width="44" height="40"/></g>
<g fill="#3a7bd5" fill-opacity="0.3"><rect x="40" y="154" width="44" height="40"/><rect x="172" y="154" width="44" height="40"/><rect x="304" y="154" width="44" height="40"/><rect x="436" y="154" width="44" height="40"/></g>
<g fill="#1d2a25" text-anchor="middle" font-size="15"><text x="62" y="180">0</text><text x="106" y="180">1</text><text x="150" y="180">2</text><text x="194" y="180">3</text><text x="238" y="180">4</text><text x="282" y="180">5</text><text x="326" y="180">6</text><text x="370" y="180">7</text><text x="414" y="180">8</text><text x="458" y="180">9</text></g>
<text x="500" y="180" fill="#3a7bd5">0 3 6 9</text>
</svg>

`for` 后面也可以是用方括号括起来的一串数，如 `[23, 31, 28]`，这叫列表，下一阶段细讲，这里先拿来用。

## while：条件成立就一直做

不知道要重复几次、只知道什么时候停时，用 `while`。例：存 1000 元，年利率 5%，利滚利几年后翻倍？

```python
money = 1000
years = 0
while money < 2000:
    money = money * 1.05
    years = years + 1
print(years, "年后变成", round(money, 2))
```

每一轮先检查条件，成立就执行循环体，再回来检查。输出 `15 年后变成 2078.93`（14 年后只有约 1979.93 元）。循环体里必须有东西让条件最终不成立，否则就是**死循环**，按 Ctrl+C 才能停下。

## break 与 continue

- `break`：立刻跳出整个循环。
- `continue`：跳过本轮剩下的部分，直接进入下一轮。

```python
for n in range(51, 100):
    if n % 7 == 0:
        print("第一个大于 50 的 7 的倍数是", n)
        break
for n in range(1, 10):
    if n % 2 == 0:
        continue
    print(n, end=" ")
```

第一段找到 56 就停，不再往下试。第二段遇到偶数就跳过，打印 `1 3 5 7 9`；`end=" "` 让 print 结尾用空格代替换行。

## 三种常见写法：累加、计数、找最大值

这三种写法几乎在每个程序里都会出现，套路都是“循环前准备一个变量，循环中更新它”：

```python
temps = [23, 31, 28, 35, 30, 26]
total = 0
hot_days = 0
highest = temps[0]
for t in temps:
    total = total + t
    if t >= 30:
        hot_days = hot_days + 1
    if t > highest:
        highest = t
print(total / 6, hot_days, highest)
```

- **累加**：`total` 从 0 开始，每轮加上一个数，最后是 173，平均约 28.83。
- **计数**：`hot_days` 从 0 开始，满足条件就加 1，30 度及以上有 3 天。
- **找最大值**：`highest` 先取第一个数（`temps[0]`），遇到更大的就替换，最后是 35。

## 常见错误

- 以为 `range(1, 10)` 包含 10。
- 把 `total = 0` 写进循环里面，每轮都被清零。
- 找最大值时初值设成 0：如果数据全是负数（如冬天的气温），结果就错成 0 了，应当用第一个数做初值。
- while 循环里忘了更新变量，程序卡住不动。

### 自测

1. `range(2, 11, 2)` 产生哪些数？
2. `for i in range(3):` 的循环体执行几次？结束后 i 是多少？
3. 把上面找 7 的倍数的程序里的 `break` 删掉，会打印几行？

答案：1. 2、4、6、8、10。2. 3 次，i 最后是 2。3. 7 行：56、63、70、77、84、91、98。
""",
        "函数": """## 给一段代码起个名字

菜谱里写“做法同上：先炒糖色”，不用再把炒糖色的步骤抄一遍。编程也一样：一段经常要用的代码，起个名字，以后用名字就行了。这就是**函数**。前面用过的 `print`、`input`、`int`、`round` 都是 Python 自带的函数，现在学自己写。

```python
def greet():
    print("你好！")
    print("欢迎学习 Python")

greet()
greet()
```

`def` 定义函数：名字后面跟括号和冒号，下面缩进的部分是**函数体**。定义时函数体并不执行；写 `greet()` 才是**调用**，执行一遍函数体。上面调用两次，打印两遍。

## 参数和返回值

大多数函数要接收数据、交回结果，就像一台机器：从入口放进原料（**参数**），从出口拿出产品（**返回值**）。

```python
def bmi(weight, height):
    return weight / height ** 2

result = bmi(60, 1.70)
print(round(result, 1))
print(round(bmi(80, 1.75), 1))
```

- `weight` 和 `height` 是**形参**，像两个空盒子；调用 `bmi(60, 1.70)` 时，按顺序把 60 放进 weight、1.70 放进 height。
- `return` 把结果交回调用的地方，整个 `bmi(60, 1.70)` 就“变成”了 60 ÷ 1.70² ≈ 20.76。打印 20.8 和 26.1。
- `return` 执行后函数立即结束，后面的代码不再执行。没有 return 的函数返回特殊值 `None`。

<svg viewBox="0 0 600 220" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<defs><marker id="f5" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#1d2a25"/></marker></defs>
<text x="60" y="78" text-anchor="middle" font-size="16" fill="#3a7bd5">60</text>
<text x="60" y="132" text-anchor="middle" font-size="16" fill="#3a7bd5">1.70</text>
<text x="60" y="40" text-anchor="middle" fill="#1d2a25">参数</text>
<line x1="85" y1="73" x2="185" y2="90" stroke="#1d2a25" stroke-width="2" marker-end="url(#f5)"/>
<line x1="85" y1="127" x2="185" y2="110" stroke="#1d2a25" stroke-width="2" marker-end="url(#f5)"/>
<rect x="190" y="40" width="230" height="120" rx="10" fill="#e9f5ee" stroke="#2f8f5b" stroke-width="2"/>
<text x="305" y="64" text-anchor="middle" font-size="16" fill="#1d2a25">函数 bmi</text>
<text x="305" y="92" text-anchor="middle" fill="#1d2a25">weight = 60</text>
<text x="305" y="112" text-anchor="middle" fill="#1d2a25">height = 1.70</text>
<text x="305" y="140" text-anchor="middle" fill="#2f8f5b">return weight / height ** 2</text>
<line x1="422" y1="100" x2="482" y2="100" stroke="#1d2a25" stroke-width="2" marker-end="url(#f5)"/>
<text x="535" y="40" text-anchor="middle" fill="#1d2a25">返回值</text>
<text x="535" y="105" text-anchor="middle" font-size="16" fill="#d0453a">20.76…</text>
<text x="305" y="190" text-anchor="middle" fill="#1d2a25">绿框里的 weight、height 是局部变量，调用结束就消失</text>
<text x="305" y="211" text-anchor="middle" fill="#1d2a25">bmi(60, 1.70) 这个调用整体被替换成返回值</text>
</svg>

**print 和 return 不一样**：print 只是显示给人看，值并没有交给程序；return 才把值交出去，供后面继续计算。

## 局部变量

函数里面赋值的变量叫**局部变量**，只在这一次调用中存在：

```python
def add_tax(price):
    tax = price * 0.1
    return price + tax

tax = 0
print(add_tax(200))
print(tax)
```

打印 220.0 和 0。函数里的 `tax` 和外面的 `tax` 是两个不同的盒子，函数里的赋值不会改动外面的那个。每次调用都从头开始，上一次调用的局部变量早已消失。这样每个函数自成一体，不会意外地互相干扰。

## 把程序拆成几个函数

稍长的程序，最好拆成几个各管一件事的函数，再由一个函数把它们串起来：

```python
def c_to_f(c):
    return c * 9 / 5 + 32

def describe(f):
    if f >= 86:
        return "炎热"
    elif f >= 59:
        return "温和"
    return "寒冷"

def main():
    for c in range(0, 41, 10):
        f = c_to_f(c)
        print(c, "摄氏度 =", f, "华氏度，", describe(f))

main()
```

打印 0、10、20、30、40 摄氏度对应的 32.0、50.0、68.0、86.0、104.0 华氏度和描述。好处：每个函数短小、名字就说明了用途；换算公式错了只改 `c_to_f` 一处；以后别的程序也能直接拿来用。一个函数最好只做一件事，长度不超过一屏。

## 常见错误

- 定义了函数却忘了调用，或者调用时忘了括号：`greet` 不会执行，`greet()` 才会。
- 想要结果却只写了 print 没写 return，拿到的是 None。
- 参数个数或顺序不对：`bmi(1.70, 60)` 不报错，但结果荒唐。
- 在调用之前还没执行到 `def`：Python 从上往下执行，要先定义后调用。

### 自测

1. `def f(x): return x * 2`，`f(f(3))` 是多少？
2. 一个函数只有 `print(5)` 没有 return，`y = 这个函数()` 之后 y 是什么？
3. 函数里的局部变量在函数外能用吗？

答案：1. 12，先 f(3) = 6，再 f(6) = 12。2. None，屏幕上会显示 5。3. 不能，调用结束它就消失了，在外面用会报 NameError。
""",
        "列表与数组": """## 一排编了号的格子

火车有一节节车厢，储物柜有一排排编了号的格子。程序里要存“一组按顺序排好的数据”时，就用**列表**：

```python
scores = [88, 92, 75, 64, 99]
names = ["小明", "小红", "小刚"]
mixed = [1, "二", 3.0, True]
empty = []
print(len(scores), sum(scores), max(scores), min(scores))
```

方括号括起来，元素之间用逗号隔开，类型可以不同，也可以是空列表。`len()` 给出元素个数，`sum`、`max`、`min` 求和、最大、最小，这里打印 `5 418 99 64`。

在 C、Java 等语言里，这种结构叫**数组**：元素类型相同，长度一开始就定好。Python 的列表更灵活，可以随时变长变短；做大量数值计算时，人们会用第三方库 numpy 提供的真正数组。

## 下标从 0 开始

每个元素有一个编号，叫**下标**（索引）。第一个元素的下标是 0，不是 1：可以理解成“离开头有几步”。

<svg viewBox="0 0 600 210" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<text x="20" y="100" font-size="16" fill="#1d2a25">scores</text>
<g fill="#ffffff" stroke="#1d2a25" stroke-width="2"><rect x="100" y="70" width="80" height="48"/><rect x="180" y="70" width="80" height="48"/><rect x="260" y="70" width="80" height="48"/><rect x="340" y="70" width="80" height="48"/><rect x="420" y="70" width="80" height="48"/></g>
<g fill="#2f8f5b" fill-opacity="0.25"><rect x="180" y="70" width="80" height="48"/><rect x="260" y="70" width="80" height="48"/><rect x="340" y="70" width="80" height="48"/></g>
<g fill="#1d2a25" text-anchor="middle" font-size="16"><text x="140" y="100">88</text><text x="220" y="100">92</text><text x="300" y="100">75</text><text x="380" y="100">64</text><text x="460" y="100">99</text></g>
<text x="20" y="58" fill="#3a7bd5">下标</text>
<g fill="#3a7bd5" text-anchor="middle"><text x="140" y="58">0</text><text x="220" y="58">1</text><text x="300" y="58">2</text><text x="380" y="58">3</text><text x="460" y="58">4</text></g>
<text x="20" y="140" fill="#d0453a">负下标</text>
<g fill="#d0453a" text-anchor="middle"><text x="140" y="140">-5</text><text x="220" y="140">-4</text><text x="300" y="140">-3</text><text x="380" y="140">-2</text><text x="460" y="140">-1</text></g>
<text x="300" y="28" text-anchor="middle" fill="#1d2a25">scores[0] 是 88，scores[-1] 是 99</text>
<line x1="180" y1="160" x2="420" y2="160" stroke="#2f8f5b" stroke-width="2"/>
<line x1="180" y1="152" x2="180" y2="168" stroke="#2f8f5b" stroke-width="2"/>
<line x1="420" y1="152" x2="420" y2="168" stroke="#2f8f5b" stroke-width="2"/>
<text x="300" y="190" text-anchor="middle" fill="#2f8f5b">scores[1:4] 取下标 1、2、3，得 [92, 75, 64]，不含下标 4</text>
</svg>

- `scores[0]` 是 88，`scores[4]` 是 99；最后一个的下标是 `len(scores) - 1`。
- 负下标从末尾数：`scores[-1]` 是最后一个 99，`scores[-2]` 是 64。
- `scores[5]` 超出范围，报 IndexError。

## 增删改查

```python
fruits = ["苹果", "香蕉", "橙子"]
fruits.append("葡萄")
fruits.insert(1, "草莓")
fruits[0] = "青苹果"
fruits.remove("香蕉")
last = fruits.pop()
print(fruits, last)
print("橙子" in fruits, fruits.index("橙子"))
```

一步步看列表的变化：

1. `append` 在末尾添加：苹果、香蕉、橙子、葡萄。
2. `insert(1, "草莓")` 插到下标 1，后面的元素往后挪：苹果、草莓、香蕉、橙子、葡萄。
3. `fruits[0] = ...` 修改下标 0 的元素：青苹果、草莓、香蕉、橙子、葡萄。
4. `remove("香蕉")` 按值删除（只删第一个）：青苹果、草莓、橙子、葡萄。
5. `pop()` 删掉最后一个并把它交回来：`last` 是“葡萄”，列表剩青苹果、草莓、橙子。

最后两行打印 `['青苹果', '草莓', '橙子'] 葡萄` 和 `True 2`：`in` 查有没有，`index` 查在哪个位置。

## 切片

`列表[起:止:步长]` 取出一段，得到一个新列表，**含起点不含终点**：

```python
nums = [0, 10, 20, 30, 40, 50]
print(nums[1:4], nums[:3], nums[3:])
print(nums[::2], nums[::-1])
```

依次是 `[10, 20, 30]`、`[0, 10, 20]`（省略起点表示从头）、`[30, 40, 50]`（省略终点表示到尾）、`[0, 20, 40]`（每隔一个取）、`[50, 40, 30, 20, 10, 0]`（步长为负，倒过来）。

## 遍历

上一阶段已经用 `for x in 列表` 逐个取出元素。同时需要下标时用 `enumerate`：

```python
names = ["小明", "小红", "小刚"]
for i, name in enumerate(names):
    print(i + 1, name)
```

打印“1 小明”“2 小红”“3 小刚”。

## 列表推导式

“对每个元素做点什么，收集成新列表”太常见了，Python 给了一种一行的写法：

```python
scores = [88, 92, 75, 64, 99]
bonus = [min(s + 5, 100) for s in scores]
high = [s for s in scores if s >= 90]
print(bonus, high)
```

读法：“对 scores 里的每个 s，算出 `min(s + 5, 100)`，放进新列表”。后面可以加 `if` 只挑一部分。结果是 `[93, 97, 80, 69, 100]` 和 `[92, 99]`。它等价于先建空列表、再在 for 循环里 append，只是更短。

## 常见错误

- 把 `scores[1]` 当成第一个元素，它其实是第二个。
- `b = a` 不是复制：两个名字指向同一个列表，改 b 时 a 也跟着变。要复制写 `b = a[:]` 或 `b = a.copy()`。
- 一边遍历一边删除元素，会漏掉一些元素。应当用推导式生成一个新列表。
- 推导式写得太长太绕时，老老实实改回 for 循环。

### 自测

1. `a = [3, 6, 9, 12]`，`a[-2]` 和 `a[1:3]` 各是什么？
2. `a = [1, 2]`，执行 `b = a` 和 `b.append(3)` 后，a 是什么？
3. 写出求 1 到 10 中所有偶数的平方的列表推导式。

答案：1. 9 和 [6, 9]。2. [1, 2, 3]，b 和 a 是同一个列表。3. `[x * x for x in range(1, 11) if x % 2 == 0]`，得 [4, 16, 36, 64, 100]。
""",
        "字典与集合": """## 按名字找，而不是按位置找

查字典时，你按字去找解释，不会去数“第 3517 个字是什么”。手机通讯录也是按名字找号码。上一课的列表只能按位置（下标）取东西；如果要“按名字找”，就该用**字典**。

## 字典：用键查值

字典由一对对“**键: 值**”组成，用花括号括起来：

```python
price = {"苹果": 6.5, "香蕉": 3.0, "橙子": 5.0}
print(price["苹果"])
price["葡萄"] = 12.0
price["香蕉"] = 2.5
del price["橙子"]
print(price)
print("苹果" in price, price.get("西瓜", 0))
for name, p in price.items():
    print(name, p)
```

- 查：`price["苹果"]` 得 6.5。
- 增和改写法一样：`price["葡萄"] = 12.0` 键不存在就新增，`price["香蕉"] = 2.5` 键已存在就修改。
- 删：`del price["橙子"]`。
- 判断键在不在用 `in`；`get("西瓜", 0)` 在键不存在时返回给定的默认值 0，而 `price["西瓜"]` 会报 KeyError。
- 遍历用 `.items()` 同时拿到键和值；只要键用 `.keys()`，只要值用 `.values()`。

**键必须唯一**，同一个键再赋值只会覆盖旧值；键要用不会被修改的类型，如字符串、数字，列表不能当键。值可以是任何东西，包括列表和另一个字典。

<svg viewBox="0 0 600 240" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<defs><marker id="d7" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#1d2a25"/></marker></defs>
<text x="140" y="24" text-anchor="middle" fill="#1d2a25">字典：键 → 值</text>
<g fill="#fdf3e3" stroke="#d08a1d" stroke-width="2"><rect x="20" y="44" width="90" height="34" rx="5"/><rect x="20" y="94" width="90" height="34" rx="5"/><rect x="20" y="144" width="90" height="34" rx="5"/></g>
<g fill="#eaf1fb" stroke="#3a7bd5" stroke-width="2"><rect x="180" y="44" width="80" height="34" rx="5"/><rect x="180" y="94" width="80" height="34" rx="5"/><rect x="180" y="144" width="80" height="34" rx="5"/></g>
<g fill="#1d2a25" text-anchor="middle"><text x="65" y="66">"苹果"</text><text x="65" y="116">"香蕉"</text><text x="65" y="166">"葡萄"</text><text x="220" y="66">6.5</text><text x="220" y="116">2.5</text><text x="220" y="166">12.0</text></g>
<g stroke="#1d2a25" stroke-width="2" marker-end="url(#d7)"><line x1="112" y1="61" x2="177" y2="61"/><line x1="112" y1="111" x2="177" y2="111"/><line x1="112" y1="161" x2="177" y2="161"/></g>
<text x="140" y="210" text-anchor="middle" fill="#1d2a25">给出键，直接找到值</text>
<line x1="300" y1="20" x2="300" y2="220" stroke="#1d2a25" stroke-dasharray="4,4"/>
<text x="450" y="24" text-anchor="middle" fill="#1d2a25">集合：math 和 phys</text>
<circle cx="410" cy="115" r="72" fill="#3a7bd5" fill-opacity="0.15" stroke="#3a7bd5" stroke-width="2"/>
<circle cx="490" cy="115" r="72" fill="#d0453a" fill-opacity="0.15" stroke="#d0453a" stroke-width="2"/>
<text x="378" y="120" text-anchor="middle" fill="#1d2a25">小明</text>
<text x="450" y="106" text-anchor="middle" fill="#1d2a25">小红</text>
<text x="450" y="130" text-anchor="middle" fill="#1d2a25">小刚</text>
<text x="522" y="120" text-anchor="middle" fill="#1d2a25">小丽</text>
<text x="390" y="206" text-anchor="middle" fill="#3a7bd5">数学</text>
<text x="510" y="206" text-anchor="middle" fill="#d0453a">物理</text>
<text x="450" y="228" text-anchor="middle" fill="#1d2a25">中间重叠部分 = math &amp; phys</text>
</svg>

## 什么时候用字典，什么时候用列表

- 数据有天然的先后顺序，按位置访问，或者要排序：用**列表**，如每天的气温、排队的人。
- 要“凭一个名字查对应的东西”：用**字典**，如商品名查价格、学号查姓名。
- 速度也不一样：在列表里找某个值，要从头一个个比；字典给出键几乎立刻就能找到，数据有几百万条也一样快。它为什么这么快，后面讲哈希表时再说。

## 集合：去重和判断是否存在

**集合**也用花括号，但只有值没有键。它有两个特点：元素**不重复**，**没有顺序**（不能用下标）。

```python
tags = ["红", "蓝", "红", "绿", "蓝", "红"]
colors = set(tags)
print(len(colors), "蓝" in colors)
math = {"小明", "小红", "小刚"}
phys = {"小红", "小丽", "小刚"}
print(sorted(math & phys), sorted(math | phys), sorted(math - phys))
```

- `set(tags)` 去掉重复，只剩 3 种颜色。判断“在不在”用 `in`，和字典一样快。
- `&` 交集（两门都选的：小刚、小红），`|` 并集（至少选一门的 4 人），`-` 差集（只选数学的：小明）。集合没有顺序，这里用 `sorted` 排好再打印，结果才固定。
- 用 `add` 加入元素；空集合要写 `set()`，因为 `{}` 表示空字典。

## 例子：统计词频

给一句话分好的词，统计每个词出现几次，并找出最常见的词：

```python
words = ["今天", "天气", "很好", "今天", "心情", "也", "很好", "今天"]
count = {}
for w in words:
    if w in count:
        count[w] += 1
    else:
        count[w] = 1
print(count)
best = max(count, key=count.get)
print(best, count[best])
```

思路：字典的键是词，值是次数。见过的词次数加 1，没见过的从 1 开始。`count[w] += 1` 是 `count[w] = count[w] + 1` 的简写。结果是今天 3 次、很好 2 次，其余各 1 次。`max(count, key=count.get)` 表示“按次数比较，找出键”，得到“今天 3”。

Python 自带的 `collections.Counter` 专门做这件事：`Counter(words).most_common(2)` 直接给出 `[('今天', 3), ('很好', 2)]`。

## 常见错误

- 用不存在的键去取值，报 KeyError；不确定时用 `in` 先查，或用 `get`。
- 想用下标取集合的元素，如 `colors[0]`，会报错，集合没有顺序。
- 以为 `{}` 是空集合，其实是空字典。

### 自测

1. `d = {"a": 1}`，执行 `d["a"] = 5` 后 d 有几个键？
2. `len(set([1, 2, 2, 3, 3, 3]))` 是多少？
3. 记录每个学生的成绩，并能按姓名查分，用列表还是字典？

答案：1. 1 个，"a" 的值被改成 5。2. 3。3. 字典，以姓名为键、成绩为值。
""",
        "字符串处理": """## 字符串是一串字符

一句话、一个文件名、一个网址，在程序里都是字符串。字符串可以看成一串**字符**排在一起，很多用法和列表一样：

```python
s = "Python编程"
print(len(s), s[0], s[-2:], s[2:6])
for ch in "你好":
    print(ch)
```

`len(s)` 是 8，一个汉字算一个字符；`s[0]` 是 P，`s[-2:]` 是“编程”，`s[2:6]` 是 thon。下标、切片、`for` 遍历、`in` 判断都能用。

但字符串**不能修改**：`s[0] = "p"` 会报 TypeError。所有“修改”方法都是生成一个新字符串交回来，原来的不变，所以要写成 `s = s.replace(...)` 才能保存结果。

## 查找、替换、分割、拼接

```python
s = "我爱北京，北京欢迎你"
print(s.find("北京"), s.find("上海"), s.count("北京"))
print(s.replace("北京", "上海"))
print(s.startswith("我"), "欢迎" in s)
line = "  小明, 90, 一班  "
parts = [p.strip() for p in line.split(",")]
print(parts)
print(" / ".join(parts))
```

- `find` 返回第一次出现的下标（2），找不到返回 -1；`count` 数出现几次（2）。
- `replace(旧, 新)` 替换所有出现的地方：“我爱上海，上海欢迎你”。
- `startswith`、`endswith` 检查开头和结尾；`in` 判断是否包含。
- `strip()` 去掉两端的空格和换行；`split(",")` 按逗号切成列表，不给参数时按空白切。这里得到 `['小明', '90', '一班']`。
- `"分隔符".join(列表)` 正好相反，把一串字符串用分隔符连起来：`小明 / 90 / 一班`。
- 另外 `upper()`、`lower()` 转换英文大小写。

拼接两三个字符串用 `+` 就行；拼接很多个时，先放进列表再 `join`，比循环里反复 `+` 快得多。

## 格式化输出

把变量的值嵌进一段文字，最方便的是 **f 字符串**：在引号前加 `f`，在花括号里写变量或表达式。冒号后面还能规定格式：

```python
name = "小红"
total = 1234567
rate = 0.256
pi = 3.14159
print(f"{name}的总分是{total:,}，增长了{rate:.1%}")
print(f"圆周率约为{pi:.2f}，编号{7:03d}")
print(f"[{42:5d}][{'左':<4}][{'右':>4}]")
```

- `:.2f` 保留 2 位小数（3.14）；`:,` 加千位分隔符（1,234,567）；`:.1%` 按百分数显示（25.6%）。
- `:03d` 整数不足 3 位前面补 0（007）；`:5d` 占 5 格右对齐；`<4`、`>4` 左、右对齐占 4 格，做表格时很有用。

## 编码与中文字符

计算机只能存数字，所以每个字符都要先对应一个编号。全世界统一的编号表叫 **Unicode**：`ord("中")` 是 20013，`chr(20013)` 又变回“中”。

编号还要按一定规则变成字节才能存进文件或在网上传输，这个规则叫**编码**。最常用的是 **UTF-8**：英文字母、数字占 1 个字节，常用汉字占 3 个字节，表情符号占 4 个字节。较老的中文 Windows 软件常用 **GBK**，汉字占 2 个字节。

<svg viewBox="0 0 600 200" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<defs><marker id="s8" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#1d2a25"/></marker></defs>
<text x="20" y="28" fill="#1d2a25">字符串 "Hi世界" 有 4 个字符，UTF-8 编码后有 8 个字节</text>
<g fill="#ffffff" stroke="#1d2a25" stroke-width="2"><rect x="40" y="44" width="60" height="40"/><rect x="110" y="44" width="60" height="40"/><rect x="220" y="44" width="140" height="40"/><rect x="390" y="44" width="140" height="40"/></g>
<g fill="#1d2a25" text-anchor="middle" font-size="16"><text x="70" y="70">H</text><text x="140" y="70">i</text><text x="290" y="70">世</text><text x="460" y="70">界</text></g>
<g stroke="#1d2a25" stroke-width="1.5" marker-end="url(#s8)"><line x1="70" y1="86" x2="70" y2="118"/><line x1="140" y1="86" x2="140" y2="118"/><line x1="290" y1="86" x2="290" y2="118"/><line x1="460" y1="86" x2="460" y2="118"/></g>
<g fill="#eaf1fb" stroke="#3a7bd5" stroke-width="1.5"><rect x="45" y="122" width="50" height="32"/><rect x="115" y="122" width="50" height="32"/></g>
<g fill="#e9f5ee" stroke="#2f8f5b" stroke-width="1.5"><rect x="220" y="122" width="46" height="32"/><rect x="267" y="122" width="46" height="32"/><rect x="314" y="122" width="46" height="32"/><rect x="390" y="122" width="46" height="32"/><rect x="437" y="122" width="46" height="32"/><rect x="484" y="122" width="46" height="32"/></g>
<g fill="#1d2a25" text-anchor="middle"><text x="70" y="143">48</text><text x="140" y="143">69</text><text x="243" y="143">e4</text><text x="290" y="143">b8</text><text x="337" y="143">96</text><text x="413" y="143">e7</text><text x="460" y="143">95</text><text x="507" y="143">8c</text></g>
<text x="105" y="180" text-anchor="middle" fill="#3a7bd5">英文：各 1 字节</text>
<text x="375" y="180" text-anchor="middle" fill="#2f8f5b">常用汉字：各 3 字节（十六进制）</text>
</svg>

```python
data = "世界".encode("utf-8")
print(data, len(data))
print(data.decode("utf-8"))
print("你好".encode("utf-8").decode("gbk"))
```

`encode` 把字符串变成字节，`decode` 把字节变回字符串。第一行打印 `b'\\xe4\\xb8\\x96\\xe7\\x95\\x8c' 6`。用对了编码，能原样变回“世界”；用错了编码，就会出现**乱码**：UTF-8 的“你好”被当成 GBK 解读，变成“浣犲ソ”。看到乱码，几乎总是编码和解码用的规则不一致。

## 常见错误

- 调用了 `s.replace(...)` 却没把结果存起来，以为 s 已经变了。
- `"年龄：" + 18` 报 TypeError，要写 `str(18)` 或用 f 字符串。
- 用 `find` 的结果直接切片，没检查 -1 的情况。
- 把字符数当成字节数：长度 2 的“你好”，UTF-8 下占 6 字节。

### 自测

1. `"a,b,,c".split(",")` 得到什么？
2. `f"{2/3:.3f}"` 显示什么？
3. 一个文件里有 100 个汉字，用 UTF-8 保存大约多少字节？用 GBK 呢？

答案：1. `['a', 'b', '', 'c']`，两个逗号之间是空字符串。2. 0.667。3. 约 300 字节；GBK 约 200 字节。
""",
        "文件读写": """## 程序结束，数据还要留下

程序里的变量都在内存中，程序一结束就没了。想把记录、成绩、设置保存下来，下次还能用，就要把它写进硬盘上的**文件**。读写文件的步骤和用笔记本一样：打开、读或写、合上。

## 打开、读、写、关闭

```python
f = open("diary.txt", "w", encoding="utf-8")
f.write("第一天：开始学 Python\\n")
f.write("第二天：学会了循环\\n")
f.close()

f = open("diary.txt", "r", encoding="utf-8")
text = f.read()
f.close()
print(text)
```

`open(文件名, 模式, encoding=编码)` 打开文件，得到一个文件对象 f。`write` 写入字符串，它不会自动换行，所以要在末尾加 `\\n`（换行符）。`read()` 一次读出全部内容，是一个字符串。用完必须 `close()`：没关闭时，写的内容可能还留在内存的缓冲区里，没真正落到硬盘上。

三种最常用的模式：

<svg viewBox="0 0 600 230" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<text x="20" y="26" fill="#1d2a25">原来的文件内容：</text>
<rect x="150" y="10" width="140" height="26" fill="#ffffff" stroke="#1d2a25"/>
<text x="220" y="28" text-anchor="middle" fill="#1d2a25">旧的一行</text>
<g fill="#1d2a25" text-anchor="middle" font-size="16"><text x="100" y="72">"r" 读</text><text x="300" y="72">"w" 写</text><text x="500" y="72">"a" 追加</text></g>
<rect x="30" y="86" width="140" height="70" fill="#eaf1fb" stroke="#3a7bd5" stroke-width="2"/>
<text x="100" y="116" text-anchor="middle" fill="#1d2a25">旧的一行</text>
<text x="100" y="140" text-anchor="middle" fill="#3a7bd5">只读，不改动</text>
<rect x="230" y="86" width="140" height="70" fill="#fbeeec" stroke="#d0453a" stroke-width="2"/>
<text x="300" y="116" text-anchor="middle" fill="#d0453a">新写的内容</text>
<text x="300" y="140" text-anchor="middle" fill="#1d2a25">旧内容被清空</text>
<rect x="430" y="86" width="140" height="70" fill="#e9f5ee" stroke="#2f8f5b" stroke-width="2"/>
<text x="500" y="116" text-anchor="middle" fill="#1d2a25">旧的一行</text>
<text x="500" y="140" text-anchor="middle" fill="#2f8f5b">新写的内容</text>
<g fill="#1d2a25" text-anchor="middle"><text x="100" y="182">文件必须存在</text><text x="300" y="182">不存在就新建</text><text x="500" y="182">不存在就新建</text><text x="100" y="204">否则报错</text><text x="300" y="204">存在就清空！</text><text x="500" y="204">接在末尾写</text></g>
</svg>

## with 语句：自动关闭

忘记 close 是常见的毛病，程序中途出错时也会跳过 close。所以实际都用 `with`：

```python
with open("diary.txt", "a", encoding="utf-8") as f:
    f.write("第三天：学会了文件读写\\n")

with open("diary.txt", encoding="utf-8") as f:
    for i, line in enumerate(f, 1):
        print(i, line.strip())
```

`with ... as f:` 下面缩进的部分用 f 读写，离开这一块时文件**自动关闭**，即使中间出错也会关。不写模式时默认是 `"r"`。直接 `for line in f` 一行一行地读，大文件也不会一下子占满内存；每行末尾带着换行符，用 `strip()` 去掉。结果打印带编号的三行日记。

**一定写上 `encoding="utf-8"`**：不写时用的是系统默认编码，中文 Windows 上常常是 GBK，同一个文件换台电脑读就成了乱码。

## 读写 CSV

CSV 是“逗号分隔的值”，一行一条记录，可以用 Excel 打开。简单的 CSV 可以自己 `split(",")`，但如果内容里本身带逗号就会切错，所以用自带的 `csv` 模块更稳妥：

```python
import csv

rows = [["姓名", "语文", "数学"], ["小明", 90, 85], ["小红", 78, 96]]
with open("scores.csv", "w", encoding="utf-8", newline="") as f:
    csv.writer(f).writerows(rows)

with open("scores.csv", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        total = int(row["语文"]) + int(row["数学"])
        print(row["姓名"], total)
```

`import csv` 引入 Python 自带的 csv 工具。`writerows` 把每个小列表写成一行；写 CSV 时加 `newline=""`，否则在 Windows 上会多出空行。`DictReader` 把第一行当表头，之后每行变成一个字典，可以用列名取值。读出来的都是字符串，计算前要 `int()`。打印“小明 175”和“小红 174”。

## 路径

文件名 `"scores.csv"` 是**相对路径**，相对于程序运行时所在的文件夹（当前工作目录），而不一定是 .py 文件所在的地方。从完整的盘符或根目录写起的叫**绝对路径**，如 `/home/xm/data/scores.csv` 或 `C:/Users/xm/data/scores.csv`（Windows 也接受正斜杠）。

拼接路径用自带的 `pathlib`，它会按操作系统自动处理分隔符：

```python
from pathlib import Path

folder = Path("data")
folder.mkdir(exist_ok=True)
p = folder / "notes.txt"
p.write_text("你好", encoding="utf-8")
print(p, p.exists(), p.read_text(encoding="utf-8"))
```

## 文件不存在时怎么办

用 `"r"` 打开不存在的文件会报 FileNotFoundError，程序就此停下。有两种处理办法：先用 `Path(...).exists()` 检查；或者用 `try ... except` 接住错误：

```python
try:
    with open("no_such_file.txt", encoding="utf-8") as f:
        print(f.read())
except FileNotFoundError:
    print("找不到文件，先建一个空的")
    open("no_such_file.txt", "w", encoding="utf-8").close()
```

`try` 里的代码出了 FileNotFoundError，就跳到 `except` 那一块执行，程序继续往下走而不是崩溃。

## 常见错误

- 想往文件里添加内容却用了 `"w"`，旧内容全部丢失。
- 忘了 `\\n`，所有内容挤在一行。
- 把读出来的 `"90"` 直接相加，得到的是字符串拼接或报错。
- 在别的文件夹里运行程序，相对路径找不到文件。

### 自测

1. 每天往日志文件末尾加一行，用什么模式？
2. `with` 块结束后，文件处于什么状态？
3. 用 `"w"` 打开一个已有 10 行的文件，什么都不写就关闭，文件还剩几行？

答案：1. `"a"` 追加模式。2. 已自动关闭。3. 0 行，"w" 一打开就清空了文件。
""",
        "栈与队列": """## 一摞盘子和一条队伍

洗好的盘子一个个往上摞，取的时候从最上面拿，最后放上去的最先被拿走。食堂排队则相反，先来的先打饭。这是两种最基本的“存取规则”：

- **栈**（stack）：**后进先出**，只在一头（栈顶）放入和取出。放入叫“压栈”（push），取出叫“弹栈”（pop）。
- **队列**（queue）：**先进先出**，从队尾进，从队头出。进入叫“入队”，离开叫“出队”。

<svg viewBox="0 0 600 260" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<defs><marker id="q10" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#1d2a25"/></marker></defs>
<text x="120" y="24" text-anchor="middle" font-size="16" fill="#1d2a25">栈：后进先出</text>
<polyline points="60,70 60,230 180,230 180,70" fill="none" stroke="#1d2a25" stroke-width="2.5"/>
<g fill="#eaf1fb" stroke="#3a7bd5" stroke-width="2"><rect x="66" y="188" width="108" height="36"/><rect x="66" y="148" width="108" height="36"/><rect x="66" y="108" width="108" height="36"/></g>
<g fill="#1d2a25" text-anchor="middle"><text x="120" y="211">A（最早）</text><text x="120" y="171">B</text><text x="120" y="131">C（最新）</text></g>
<line x1="95" y1="40" x2="95" y2="100" stroke="#2f8f5b" stroke-width="2" marker-end="url(#q10)"/>
<line x1="145" y1="100" x2="145" y2="40" stroke="#d0453a" stroke-width="2" marker-end="url(#q10)"/>
<text x="88" y="56" text-anchor="end" fill="#2f8f5b">压入</text>
<text x="158" y="60" fill="#d0453a">弹出</text>
<text x="120" y="252" text-anchor="middle" fill="#1d2a25">append 压入，pop 弹出</text>
<text x="420" y="24" text-anchor="middle" font-size="16" fill="#1d2a25">队列：先进先出</text>
<line x1="280" y1="110" x2="560" y2="110" stroke="#1d2a25" stroke-width="2.5"/>
<line x1="280" y1="166" x2="560" y2="166" stroke="#1d2a25" stroke-width="2.5"/>
<g fill="#fdf3e3" stroke="#d08a1d" stroke-width="2"><rect x="320" y="118" width="70" height="40"/><rect x="395" y="118" width="70" height="40"/><rect x="470" y="118" width="70" height="40"/></g>
<g fill="#1d2a25" text-anchor="middle"><text x="355" y="143">A</text><text x="430" y="143">B</text><text x="505" y="143">C</text></g>
<line x1="320" y1="200" x2="270" y2="200" stroke="#d0453a" stroke-width="2" marker-end="url(#q10)"/>
<line x1="590" y1="200" x2="545" y2="200" stroke="#2f8f5b" stroke-width="2" marker-end="url(#q10)"/>
<text x="300" y="222" text-anchor="middle" fill="#d0453a">队头出队</text>
<text x="555" y="222" text-anchor="middle" fill="#2f8f5b">队尾入队</text>
<text x="420" y="88" text-anchor="middle" fill="#1d2a25">A 最早来，最先离开</text>
<text x="420" y="252" text-anchor="middle" fill="#1d2a25">deque：append 入队，popleft 出队</text>
</svg>

栈和队列都不是新的“容器”，而是对存取方式加的限制。正因为只许这样存取，程序的意图一目了然，也不容易出错。

## 用列表实现栈

列表的末尾正好当栈顶：`append` 压栈，`pop()` 弹出最后一个，`stack[-1]` 看一眼栈顶但不取出。

```python
stack = []
stack.append("A")
stack.append("B")
stack.append("C")
print(stack.pop(), stack.pop(), stack)
```

打印 `C B ['A']`：最后放进去的 C 最先出来。

### 用途一：括号匹配

写代码、写公式时，括号必须一一配对、正确嵌套。规则是：遇到左括号压栈；遇到右括号就弹出栈顶，看是不是配对的那种；最后栈必须是空的。

```python
def balanced(text):
    pairs = {")": "(", "]": "[", "}": "{"}
    stack = []
    for ch in text:
        if ch in "([{":
            stack.append(ch)
        elif ch in ")]}":
            if not stack or stack.pop() != pairs[ch]:
                return False
    return not stack

print(balanced("f(a[0]) + {b}"), balanced("(1 + 2))"), balanced("[(])"))
```

打印 `True False False`。第二个式子多了一个右括号，遇到它时栈已经空了；第三个式子遇到 `]` 时栈顶是 `(`，配不上。非括号的字符直接跳过。`not stack` 在栈为空时为 True。

### 用途二：撤销

编辑器每做一步操作，就把操作前的状态压栈；按“撤销”时弹出最近的一个恢复。因为最后做的最先被撤销，正好是后进先出。浏览器的“后退”按钮也是一个栈。

```python
text = ""
history = []
for word in ["我", "爱", "编程"]:
    history.append(text)
    text = text + word
print(text)
text = history.pop()
print(text)
```

打字三次后是“我爱编程”；撤销一次回到“我爱”。

## 用 deque 实现队列

列表也能当队列用（`pop(0)` 从开头取出），但取走开头的元素后，后面所有元素都要往前挪一格，元素多时很慢。Python 自带的 `collections.deque`（双端队列）两头存取都很快：

```python
from collections import deque

tasks = deque()
tasks.append("打印报告")
tasks.append("打印照片")
tasks.append("打印合同")
while tasks:
    job = tasks.popleft()
    print(f"正在处理：{job}，还剩 {len(tasks)} 个")
```

`append` 从队尾入队，`popleft` 从队头出队，按提交的先后依次处理，最后剩 0 个。`while tasks:` 在队列非空时继续。打印机任务、客服排号、服务器处理请求、消息传递，都是这样“排队任务”。

## 常见错误

- 对空栈 `pop()` 或对空队列 `popleft()`，报 IndexError；先检查是否为空。
- 用 `pop(0)` 做大队列，越来越慢。
- 选反了规则：需要“先来先办”时用了栈，最后提交的反而最先处理。

### 自测

1. 依次压入 1、2、3，再弹出两次，栈里还剩什么？
2. 依次入队 1、2、3，再出队一次，出来的是谁？
3. `balanced("{[()]}")` 返回什么？

答案：1. 只剩 1。2. 1，先进先出。3. True。
""",
        "调试": """## 程序出错是常态

医生看病，先听症状、做检查、缩小范围，最后才下结论。程序出错时也一样：不要凭感觉乱改，而要**收集证据、定位、验证**。找出并改正错误的过程叫**调试**（debug）。职业程序员写代码的时间里，有很大一部分花在调试上，这完全正常。

错误分两类：一类让程序停下并给出**报错信息**；另一类程序照常运行，只是结果不对，叫**逻辑错误**，更难找。

## 读懂报错信息的每一行

下面这个程序计算每个人的平均分，运行后先打印了“小明 85.0”，接着崩溃了：

```text
def average(nums):
    return sum(nums) / len(nums)

def report(data):
    for name, nums in data.items():
        print(name, average(nums))

report({"小明": [90, 80], "小红": []})
```

报错信息（叫 **traceback**，回溯）是这样的：

```text
Traceback (most recent call last):
  File "report.py", line 8, in <module>
    report({"小明": [90, 80], "小红": []})
  File "report.py", line 6, in report
    print(name, average(nums))
  File "report.py", line 2, in average
    return sum(nums) / len(nums)
ZeroDivisionError: division by zero
```

<svg viewBox="0 0 600 250" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<defs><marker id="g11" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#1d2a25"/></marker></defs>
<text x="20" y="24" fill="#1d2a25">函数一层层调用，报错按调用顺序从外到内列出</text>
<rect x="20" y="40" width="300" height="40" rx="6" fill="#ffffff" stroke="#1d2a25" stroke-width="2"/>
<text x="34" y="65" fill="#1d2a25">第 8 行（主程序）调用 report</text>
<rect x="60" y="96" width="300" height="40" rx="6" fill="#ffffff" stroke="#1d2a25" stroke-width="2"/>
<text x="74" y="121" fill="#1d2a25">第 6 行（report 里）调用 average</text>
<rect x="100" y="152" width="300" height="40" rx="6" fill="#fbeeec" stroke="#d0453a" stroke-width="2"/>
<text x="114" y="177" fill="#d0453a">第 2 行（average 里）真正出事</text>
<rect x="20" y="204" width="400" height="36" rx="6" fill="#fdf3e3" stroke="#d08a1d" stroke-width="2"/>
<text x="34" y="227" fill="#1d2a25">ZeroDivisionError：错误类型 + 说明</text>
<g stroke="#1d2a25" stroke-width="2" marker-end="url(#g11)"><line x1="40" y1="80" x2="74" y2="96"/><line x1="80" y1="136" x2="114" y2="152"/></g>
<line x1="470" y1="226" x2="470" y2="50" stroke="#2f8f5b" stroke-width="3" marker-end="url(#g11)"/>
<text x="484" y="120" fill="#2f8f5b">从下往上读</text>
<text x="484" y="144" fill="#2f8f5b">先看最后一行，</text>
<text x="484" y="168" fill="#2f8f5b">再看离它最近</text>
<text x="484" y="192" fill="#2f8f5b">的那一层</text>
</svg>

**从最后一行往上读**：

1. 最后一行：`ZeroDivisionError` 是**错误类型**，冒号后是说明——除以零了。
2. 紧挨着的上面两行：出错位置在 average 函数的第 2 行，代码是 `sum(nums) / len(nums)`。
3. 再往上：average 是被 report 的第 6 行调用的，report 又是被第 8 行调用的。这条“调用链”告诉你错误是怎样一路走到那里的。

结论：小红的成绩列表是空的，`len(nums)` 为 0。改法：在 average 里先判断 `if not nums: return 0`，或在 report 里跳过空列表。新版本的 Python 还会用 `~` 和 `^` 符号在代码下面标出出错的那一段。

## 用打印定位逻辑错误

下面的函数想求列表中正数的平均值，[4, -2, 6, 0] 应该得 5.0，却打印了 2.5：

```python
def average_positive(nums):
    total = 0
    count = 0
    for x in nums:
        if x > 0:
            total += x
        count += 1
        print("调试：", x, total, count)
    return total / count

print(average_positive([4, -2, 6, 0]))
```

没有报错，只好自己找证据。在循环里加一行 print，看每一步的中间值：total 依次是 4、4、10、10，正确；count 却是 1、2、3、4，连负数和 0 也算进去了。原来 `count += 1` 少缩进了一层，跑到了 if 外面。把它移进 if 里，结果就是 10 ÷ 2 = 5.0。找到问题后记得删掉调试用的 print。

## 用断点一步步看

打印要改代码、反复运行，**断点**更方便：让程序停在某一行，查看此刻所有变量的值，再一行一行往下走。

- 在 VS Code 里，点击行号左边出现一个红点，按 F5 以调试模式运行，程序停在红点处；左侧面板显示所有变量，按 F10 执行下一行，F11 进入函数内部。
- 不用编辑器时，在代码里写一行 `breakpoint()`，运行到这里会进入命令行调试器：输入 `p total` 打印变量，`n` 执行下一行，`s` 进入函数，`c` 继续运行，`q` 退出。

## 把大问题缩小成最小的出错例子

程序有几百行、输入数据有几万条时，先别盯着整体看，而要缩小范围：

- **缩小输入**：把数据砍掉一半，错误还在吗？在，就再砍一半；不在了，问题就在被砍掉的那一半里。几次之后，往往只剩一两条“罪魁祸首”。
- **缩小代码**：注释掉与问题无关的部分，直到剩下几行仍能重现错误。
- 得到的**最小出错例子**常常让原因一目了然；需要请教别人时，也只需贴这几行。

## 常见错误类型

- `SyntaxError`、`IndentationError`：语法或缩进写错，程序根本没开始运行。
- `NameError`：名字没定义，多半是拼错了，或者在定义之前就使用了。
- `TypeError`：类型不对，如字符串加数字、参数个数不对。
- `ValueError`：类型对但值不行，如 `int("abc")`。
- `IndexError`、`KeyError`：下标越界、字典里没有这个键。
- `AttributeError`：对象没有这个方法，如对整数调用 `.append`。
- `ZeroDivisionError`、`FileNotFoundError`：除以零、文件不存在。

调试的习惯：**一次只改一处**，改完立刻重新运行验证；先想清楚“我预期的值是多少”，再去看实际值。

### 自测

1. 一份 traceback 很长，应该先看哪里？
2. `int("3.5")` 报的是哪种错误？
3. 程序没有报错但结果不对，第一步该做什么？

答案：1. 最后一行的错误类型和说明，再往上看离它最近的那行代码。2. ValueError。3. 在关键位置打印中间值或设断点，对照自己预期的值，找出第一个出现偏差的地方。
""",
        "测试": """## 改了这里，坏了那里

修好一个错误，却不知不觉弄坏了另一个功能——这是写程序最常见的烦恼。每次改动后都手工把所有功能试一遍，既累又容易漏。**测试**就是写一段代码去检查另一段代码：把“输入什么、应该得到什么”写下来，一条命令就能全部重新检查一遍。

测试的好处：

- 改动后立刻知道有没有弄坏什么，敢放心修改代码；
- 测试本身就是说明书，告诉别人这个函数该怎么用、会得到什么；
- 写测试时被迫想清楚各种特殊情况。

## 断言

`assert 条件, 说明` 的意思是“我断定这个条件成立”。条件为 True 时什么也不发生；为 False 时立即报 `AssertionError`，并显示说明。

```python
def median(nums):
    s = sorted(nums)
    n = len(s)
    mid = n // 2
    if n % 2 == 1:
        return s[mid]
    return (s[mid - 1] + s[mid]) / 2

assert median([3, 1, 2]) == 2
assert median([4, 1, 3, 2]) == 2.5, "偶数个时应取中间两个的平均"
print("全部通过")
```

中位数是排好序后正中间的那个数；个数为偶数时取中间两个的平均。两条断言都成立，打印“全部通过”。如果函数写错了，就会在出错的那一条停下。

## 给一个函数写几条单元测试

只检查一个小单元（通常是一个函数）的测试叫**单元测试**。习惯上把它们写成以 `test_` 开头的函数，每个检查一种情况：

```python
def median(nums):
    if not nums:
        raise ValueError("空列表没有中位数")
    s = sorted(nums)
    mid = len(s) // 2
    if len(s) % 2 == 1:
        return s[mid]
    return (s[mid - 1] + s[mid]) / 2

def test_odd():
    assert median([5, 1, 3]) == 3

def test_even():
    assert median([1, 2, 3, 4]) == 2.5

def test_single():
    assert median([7]) == 7

def test_negative_and_repeat():
    assert median([-1, -1, 5]) == -1

def test_empty():
    try:
        median([])
        assert False, "空列表应该报错"
    except ValueError:
        pass

for t in [test_odd, test_even, test_single, test_negative_and_repeat, test_empty]:
    t()
print("5 条测试全部通过")
```

`raise ValueError(...)` 是主动报错：空列表没有合理的答案，与其返回一个错的数，不如明确告诉调用者。`test_empty` 检查“确实报了这个错”：如果没报错，就执行到 `assert False`，测试失败。

实际项目里，人们用测试工具 **pytest**：把这些 test_ 函数放进 `test_` 开头的文件，在终端输入 `pytest`，它会自动找到并运行所有测试，报告哪些通过、哪些失败、失败在哪一行。Python 自带的 `unittest` 模块也能做同样的事。

## 边界情况

错误最爱藏在“边上”。挑测试数据时，除了普通情况，专门想一想：

- **空**：空列表、空字符串、0；
- **一个**：只有一个元素；
- **最大最小**：刚好等于界限的值，比如及格线 60 分、59 分和 100 分；
- **特殊值**：负数、重复的值、已经排好序或完全倒序的输入；
- **奇偶**：像中位数这样，奇数个和偶数个走不同的分支，两种都要测。

普通数据往往测不出毛病，边界数据才是测试的价值所在。

## 先写测试再写代码

有一种做法叫**测试驱动开发**（TDD）：在写函数之前，先写测试。

<svg viewBox="0 0 600 260" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<defs><marker id="t12" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#1d2a25"/></marker></defs>
<circle cx="300" cy="66" r="56" fill="#fbeeec" stroke="#d0453a" stroke-width="2.5"/>
<text x="300" y="60" text-anchor="middle" font-size="16" fill="#d0453a">红</text>
<text x="300" y="82" text-anchor="middle" fill="#1d2a25">写测试，失败</text>
<circle cx="460" cy="180" r="56" fill="#e9f5ee" stroke="#2f8f5b" stroke-width="2.5"/>
<text x="460" y="174" text-anchor="middle" font-size="16" fill="#2f8f5b">绿</text>
<text x="460" y="196" text-anchor="middle" fill="#1d2a25">写到刚好通过</text>
<circle cx="140" cy="180" r="56" fill="#eaf1fb" stroke="#3a7bd5" stroke-width="2.5"/>
<text x="140" y="174" text-anchor="middle" font-size="16" fill="#3a7bd5">整理</text>
<text x="140" y="196" text-anchor="middle" fill="#1d2a25">改得更清楚</text>
<path d="M356,72 Q420,90 444,122" fill="none" stroke="#1d2a25" stroke-width="2" marker-end="url(#t12)"/>
<path d="M404,196 Q300,232 196,196" fill="none" stroke="#1d2a25" stroke-width="2" marker-end="url(#t12)"/>
<path d="M156,122 Q180,90 242,72" fill="none" stroke="#1d2a25" stroke-width="2" marker-end="url(#t12)"/>
<text x="300" y="252" text-anchor="middle" fill="#1d2a25">整理时测试一直保持全绿；再加下一条测试，开始新一轮</text>
<text x="20" y="30" fill="#1d2a25">一次只前进一小步</text>
</svg>

1. **红**：写一条描述新功能的测试，运行，它失败（函数还没写，当然失败）。
2. **绿**：写最少的代码，让测试通过。
3. **整理**：在测试保护下把代码改得更清楚，确认测试依然全部通过。

这样做的好处是，你在动手之前就想清楚了“正确”是什么样子，而且每一行代码都有测试守着。不必事事都这样做，但修 bug 时值得养成一个习惯：先写一条能重现这个 bug 的测试，看它失败，再去修，修好后它通过——这个 bug 以后就再也回不来了。

## 常见错误

- 测试里的“期望值”是照着程序的输出抄的，程序错了测试也跟着错。期望值要自己独立算出来。
- 只测普通情况，不测边界。
- 一条测试检查太多东西，失败时不知道是哪里错了。
- 比较小数时用 `==`：`0.1 + 0.2 == 0.3` 是 False，要比较 `abs(a - b) < 1e-9`。

### 自测

1. `assert 1 + 1 == 3` 运行后会怎样？
2. 给“判断是否及格（大于等于 60）”的函数写测试，至少应该测哪几个分数？
3. TDD 的三步是什么？

答案：1. 报 AssertionError，程序停下。2. 59、60 这两个边界，再加上 0、100 和一个普通分数。3. 红（写失败的测试）、绿（写代码让它通过）、整理（重构代码）。
""",
        "模块与包": """## 一个文件装不下了

程序写到几百上千行，全部挤在一个文件里，就像把所有衣服塞进一个箱子：找东西难，改一处怕牵连别处。办法是**按用途分到多个文件里**。每个 `.py` 文件就是一个**模块**；把几个相关的模块放进一个文件夹，就是一个**包**。

## 把代码分到多个文件，再导入

在同一个文件夹里建两个文件。`geometry.py` 放几何计算：

```python
# 文件 geometry.py
PI = 3.14159

def circle_area(r):
    return PI * r * r

def rect_area(w, h):
    return w * h

if __name__ == "__main__":
    print("自检：", circle_area(1))
```

`main.py` 用它：

```python
# 文件 main.py
import geometry
from geometry import rect_area

print(geometry.circle_area(2))
print(rect_area(3, 4), geometry.PI)
```

运行 `python main.py`，打印 12.56636 和 `12 3.14159`。

- `import geometry`：导入整个模块，用 `模块名.名字` 来用里面的东西。名字前带着出处，一看就知道从哪来。
- `from geometry import rect_area`：只取出一个名字，直接用。
- `import geometry as geo`：起个短一点的别名。
- 导入时，Python 会把 geometry.py 从头执行一遍。`if __name__ == "__main__":` 下面的代码只在**直接运行这个文件**时执行，被别人导入时不执行，所以适合放自检或演示代码。

Python 自带了大量模块，叫**标准库**，装好 Python 就能用：`math`（数学函数）、`random`（随机数）、`datetime`（日期时间）、`csv`、`pathlib`，还有前面用过的 `collections`：

```python
import math
import random
from datetime import date

print(math.sqrt(16), math.pi)
print(random.randint(1, 6))
print(date(2025, 1, 1).weekday())
```

依次打印 4.0 和 3.141592653589793、一个 1 到 6 之间的随机整数（每次运行可能不同）、2（weekday 把星期一记作 0，2025 年 1 月 1 日是星期三）。

## 包：装模块的文件夹

模块再多，就按功能放进文件夹：

```text
shop/
    __init__.py
    cart.py
    payment.py
main.py
```

`shop` 就是一个包，`__init__.py` 表示“这个文件夹是包”（可以是空文件）。在 main.py 里写 `from shop import cart` 或 `from shop.payment import pay`。

## 用 pip 安装别人的库

标准库之外，世界各地的人把写好的库发布在 PyPI（Python 包索引）上，有几十万个：处理表格的 pandas、画图的 matplotlib、做网络请求的 requests……用 Python 自带的 **pip** 一条命令就能装上：

```bash
pip install requests
pip install "pandas==2.2.2"
pip list
pip uninstall requests
```

依次是：安装最新版、安装指定版本、列出已安装的库、卸载。有的系统要写 `pip3` 或 `python -m pip`。

## 虚拟环境的作用

问题来了：项目 A 需要某个库的 1.x 版，项目 B 需要 2.x 版，全都装在一个 Python 里，必然打架。**虚拟环境**给每个项目一个独立的小房间，各装各的库，互不干扰：

<svg viewBox="0 0 600 236" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<rect x="20" y="20" width="560" height="44" rx="8" fill="#f2f2f2" stroke="#1d2a25" stroke-width="1.5"/>
<text x="300" y="47" text-anchor="middle" fill="#1d2a25">电脑上安装的 Python（只放标准库，尽量不往这里装东西）</text>
<rect x="40" y="90" width="240" height="110" rx="8" fill="#eaf1fb" stroke="#3a7bd5" stroke-width="2"/>
<text x="160" y="114" text-anchor="middle" font-size="16" fill="#1d2a25">项目 A / .venv</text>
<text x="160" y="142" text-anchor="middle" fill="#3a7bd5">库甲 1.5</text>
<text x="160" y="166" text-anchor="middle" fill="#3a7bd5">requests</text>
<rect x="320" y="90" width="240" height="110" rx="8" fill="#e9f5ee" stroke="#2f8f5b" stroke-width="2"/>
<text x="440" y="114" text-anchor="middle" font-size="16" fill="#1d2a25">项目 B / .venv</text>
<text x="440" y="142" text-anchor="middle" fill="#2f8f5b">库甲 2.0</text>
<text x="440" y="166" text-anchor="middle" fill="#2f8f5b">pandas</text>
<line x1="160" y1="64" x2="160" y2="90" stroke="#1d2a25" stroke-dasharray="4,3"/>
<line x1="440" y1="64" x2="440" y2="90" stroke="#1d2a25" stroke-dasharray="4,3"/>
<text x="300" y="150" text-anchor="middle" font-size="22" fill="#d0453a">≠</text>
<text x="300" y="226" text-anchor="middle" fill="#1d2a25">同一个库的不同版本，各在各的房间里</text>
</svg>

```bash
python -m venv .venv
source .venv/bin/activate
pip install requests
pip freeze > requirements.txt
deactivate
```

第一行在项目文件夹里建一个名为 `.venv` 的虚拟环境；第二行激活它（Windows 上是运行 `.venv` 文件夹里 Scripts 下的 activate），终端提示符前会出现 `(.venv)`；此后 pip 装的库只进这个环境。`pip freeze > requirements.txt` 把用到的库和版本记进文件，别人拿到项目后执行 `pip install -r requirements.txt` 就能装上完全一样的一套。`deactivate` 退出。

## 常见错误

- 把自己的文件起名为 `random.py`、`math.py`：`import random` 导入的是你自己的文件，而不是标准库。
- 装库时没激活虚拟环境，库装到了别处，运行时报 `ModuleNotFoundError`。
- 两个模块互相导入对方，形成循环，容易出错；把共用的部分提到第三个模块里。
- 用 `from 模块 import *` 一下子导入所有名字，不知道哪个名字从哪来，还可能互相覆盖。

### 自测

1. `import geometry` 之后，怎样调用里面的 rect_area？
2. 别人导入你的模块时，`if __name__ == "__main__":` 下面的代码会执行吗？
3. 为什么每个项目要用自己的虚拟环境？

答案：1. `geometry.rect_area(3, 4)`。2. 不会，只有直接运行这个文件时才执行。3. 不同项目需要的库和版本不同，分开装才不会互相冲突，也便于用 requirements.txt 复现。
""",
        "面向对象": """## 模板和按模板造出的东西

做月饼要用模具：模具只有一个，用它能压出很多月饼，每个月饼的馅可以不同。程序里，**类**（class）就是模具，**对象**是按模具造出来的一个个具体的东西。

到目前为止，数据（变量、列表、字典）和处理数据的函数是分开的。面向对象把它们捆在一起：一个对象既记着自己的数据（**属性**），又带着能对这些数据做的事（**方法**）。其实你早就在用对象了：列表就是对象，`append`、`pop` 就是它的方法。

## 定义类，创建对象

```python
class Student:
    def __init__(self, name):
        self.name = name
        self.scores = []

    def add_score(self, s):
        self.scores.append(s)

    def average(self):
        if not self.scores:
            return 0
        return sum(self.scores) / len(self.scores)

a = Student("小明")
b = Student("小红")
a.add_score(90)
a.add_score(80)
b.add_score(95)
print(a.name, a.average(), b.name, b.average())
```

逐行解释：

- `class Student:` 定义一个叫 Student 的类，类名习惯首字母大写。
- `__init__` 是特殊方法（前后各两个下划线），**创建对象时自动调用**，用来设置初始属性。
- `self` 指“正在被操作的这个对象自己”。`self.name = name` 把名字存进这个对象。每个方法的第一个参数都是 self，调用时不用自己传。
- `Student("小明")` 按模板造出一个对象；a 和 b 是两个独立的对象，各有各的 name 和 scores。
- `a.add_score(90)` 调用方法，相当于 `Student.add_score(a, 90)`，self 就是 a。

打印 `小明 85.0 小红 95.0`。

<svg viewBox="0 0 600 240" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<defs><marker id="o14" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#1d2a25"/></marker></defs>
<rect x="20" y="40" width="200" height="150" rx="8" fill="#fdf3e3" stroke="#d08a1d" stroke-width="2" stroke-dasharray="6,4"/>
<text x="120" y="30" text-anchor="middle" fill="#d08a1d">类 Student（模板）</text>
<text x="36" y="70" fill="#1d2a25">属性：</text>
<text x="56" y="94" fill="#1d2a25">name、scores</text>
<text x="36" y="126" fill="#1d2a25">方法：</text>
<text x="56" y="150" fill="#1d2a25">add_score()</text>
<text x="56" y="174" fill="#1d2a25">average()</text>
<rect x="330" y="30" width="240" height="80" rx="8" fill="#eaf1fb" stroke="#3a7bd5" stroke-width="2"/>
<text x="346" y="54" fill="#3a7bd5">对象 a</text>
<text x="346" y="78" fill="#1d2a25">name = "小明"</text>
<text x="346" y="100" fill="#1d2a25">scores = [90, 80]</text>
<rect x="330" y="130" width="240" height="80" rx="8" fill="#e9f5ee" stroke="#2f8f5b" stroke-width="2"/>
<text x="346" y="154" fill="#2f8f5b">对象 b</text>
<text x="346" y="178" fill="#1d2a25">name = "小红"</text>
<text x="346" y="200" fill="#1d2a25">scores = [95]</text>
<g stroke="#1d2a25" stroke-width="2" marker-end="url(#o14)"><line x1="222" y1="100" x2="326" y2="72"/><line x1="222" y1="130" x2="326" y2="168"/></g>
<text x="274" y="74" text-anchor="middle" fill="#1d2a25">造出</text>
<text x="300" y="232" text-anchor="middle" fill="#1d2a25">一个模板，可以造出许多对象；每个对象有自己的属性值，共用同一套方法</text>
</svg>

## 继承

几种东西大部分相同、只有少数不同时，可以先写一个通用的**父类**，再让**子类**继承它：子类自动拥有父类的全部属性和方法，只需写出不同的部分。

```python
class Shape:
    def __init__(self, name):
        self.name = name

    def area(self):
        return 0

    def describe(self):
        return f"{self.name}的面积是{self.area():.2f}"

class Circle(Shape):
    def __init__(self, r):
        super().__init__("圆")
        self.r = r

    def area(self):
        return 3.14159 * self.r ** 2

class Rect(Shape):
    def __init__(self, w, h):
        super().__init__("长方形")
        self.w = w
        self.h = h

    def area(self):
        return self.w * self.h

for s in [Circle(1), Rect(3, 4)]:
    print(s.describe())
```

- `class Circle(Shape):` 表示 Circle 继承 Shape。
- `super().__init__("圆")` 先调用父类的初始化，设置好 name。
- 子类重新写了 `area`，叫**重写**：调用时用的是子类自己的版本。
- `describe` 只在父类里写了一次，两个子类都能用；它内部调用的 `self.area()` 会自动选对版本。打印“圆的面积是3.14”和“长方形的面积是12.00”。

同一句 `s.describe()`，对不同的对象做出各自正确的事，这叫**多态**。以后要加三角形，只需再写一个子类，循环那段代码一个字都不用改。

## 什么时候值得用类

- **值得**：一组数据总是和几个专门处理它的函数一起出现，比如账户和存取款、游戏角色和移动攻击；需要造出很多个同类的东西，各自有自己的状态。
- **不必**：只是一次性的计算，几个函数就够了；只是存几项数据，用字典也很清楚。
- 继承只用在真正“是一种”的关系上：圆**是一种**图形。仅仅“用到了”某样东西，不要用继承。继承层次超过两三层，代码就很难追踪了。

## 常见错误

- 方法定义里忘写 `self`，调用时报 TypeError，说参数个数不对。
- 在方法里写 `name = name` 而不是 `self.name = name`，值没存进对象，方法结束就丢了。
- 子类写了 `__init__` 却忘了调用 `super().__init__(...)`，父类设置的属性不存在，报 AttributeError。
- 把 `Student` 和 `Student()` 混淆：前者是类本身，后者才是造出的对象。

### 自测

1. `c = Student("小刚")` 之后，`c.average()` 返回多少？
2. 在 Shape 的例子里，`Rect(2, 5).describe()` 返回什么？
3. 类和对象是什么关系？

答案：1. 0，scores 还是空列表。2. “长方形的面积是10.00”。3. 类是模板，对象是按模板造出来的具体个体；一个类可以造出许多对象。
""",
        "版本管理 Git": """## 文件名里的“最终版”

“报告_最终版.docx”“报告_最终版2.docx”“报告_真的最终版.docx”——很多人都这样保存过文件。写程序时问题更严重：改坏了想退回昨天的样子；想知道某一行是谁、什么时候、为什么改的；两个人同时改同一个项目……**版本管理**就是解决这些问题的工具，最流行的是 **Git**。

Git 把项目的每一个保存点都完整地记录下来，可以随时查看、比较、退回。它是分布式的：每个人的电脑上都有一份完整的历史，没网也能工作。

## 提交：给项目拍一张快照

在项目文件夹里：

```bash
git init
git add main.py
git commit -m "实现成绩统计"
git status
git log --oneline
git diff
```

- `git init`：把当前文件夹变成一个 Git 仓库（只需一次）。
- `git add`：把改动放进“暂存区”，表示“这些要进入下一次快照”；`git add .` 表示当前文件夹里的全部改动。
- `git commit -m "说明"`：正式保存一次**提交**（commit），也就是一张快照，附上一句说明。每个提交有一个唯一编号，如 `3f2a9c1`。
- `git status` 看哪些文件改了、哪些已暂存；`git log` 看提交历史；`git diff` 看具体改了哪几行。

提交说明要写清楚“做了什么”，“修复空列表求平均时除以零”远比“修改”有用。一次提交只做一件事，出了问题容易定位和撤回。

## 分支与合并

要开发一个新功能，又不想影响能正常使用的主线，就开一条**分支**：

```bash
git switch -c login
git add .
git commit -m "加登录页面"
git switch main
git merge login
```

`git switch -c login` 新建并切换到 login 分支，之后的提交都在这条线上，main 保持不动。功能做完、测试通过，切回 main，`git merge login` 把它**合并**进来。如果两边都有新提交，Git 会生成一个**合并提交**，把两条线汇到一起。

<svg viewBox="0 0 600 300" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<defs><marker id="v15" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#1d2a25"/></marker></defs>
<text x="20" y="64" fill="#3a7bd5">main</text>
<text x="20" y="144" fill="#2f8f5b">login</text>
<g stroke="#1d2a25" stroke-width="2.5" fill="none"><line x1="90" y1="60" x2="520" y2="60"/><path d="M180,60 Q200,140 260,140 L380,140 Q440,140 470,60"/></g>
<g fill="#3a7bd5" stroke="#1d2a25" stroke-width="1.5"><circle cx="100" cy="60" r="12"/><circle cx="180" cy="60" r="12"/><circle cx="330" cy="60" r="12"/></g>
<g fill="#2f8f5b" stroke="#1d2a25" stroke-width="1.5"><circle cx="270" cy="140" r="12"/><circle cx="370" cy="140" r="12"/></g>
<circle cx="470" cy="60" r="14" fill="#d08a1d" stroke="#1d2a25" stroke-width="1.5"/>
<text x="470" y="34" text-anchor="middle" fill="#d08a1d">合并提交</text>
<text x="330" y="34" text-anchor="middle" fill="#1d2a25">同事的提交</text>
<text x="320" y="174" text-anchor="middle" fill="#2f8f5b">在分支上开发，不影响 main</text>
<text x="540" y="64" fill="#1d2a25">时间 →</text>
<g fill="#ffffff" stroke="#1d2a25" stroke-width="1.5"><rect x="20" y="214" width="100" height="40" rx="6"/><rect x="170" y="214" width="100" height="40" rx="6"/><rect x="320" y="214" width="100" height="40" rx="6"/><rect x="470" y="214" width="110" height="40" rx="6"/></g>
<g fill="#1d2a25" text-anchor="middle"><text x="70" y="239">工作区</text><text x="220" y="239">暂存区</text><text x="370" y="239">本地仓库</text><text x="525" y="239">远程仓库</text></g>
<g stroke="#1d2a25" stroke-width="2" marker-end="url(#v15)"><line x1="122" y1="234" x2="167" y2="234"/><line x1="272" y1="234" x2="317" y2="234"/><line x1="422" y1="234" x2="467" y2="234"/></g>
<polyline points="525,256 525,268 70,268 70,258" fill="none" stroke="#1d2a25" stroke-width="2" marker-end="url(#v15)"/>
<g fill="#1d2a25" text-anchor="middle"><text x="145" y="208">add</text><text x="295" y="208">commit</text><text x="445" y="208">push</text><text x="295" y="290">pull（取回远程的新提交并合并）</text></g>
</svg>

如果两条分支改了同一个文件的同一处，Git 无法替你决定保留哪个，会报告**冲突**。打开文件会看到 `<<<<<<<`、`=======`、`>>>>>>>` 标出的两个版本，手工改成正确的样子，删掉这些标记，再 `git add` 和 `git commit` 即可。

## 远程仓库和推送

GitHub、Gitee、GitLab 等网站提供**远程仓库**，让团队共享代码，也是一份异地备份。

```bash
git clone https://github.com/某人/项目.git
git remote -v
git push origin main
git pull
```

- `git clone`：把远程仓库完整地复制到本地，包括全部历史。
- `git remote -v`：查看本地仓库连着哪个远程仓库，通常叫 `origin`。
- `git push`：把本地的新提交**推送**上去；`git pull`：把别人推送的新提交**拉取**下来并合并。

## 多人协作的基本流程

1. 开始工作前先 `git pull`，拿到最新的代码。
2. 为自己的任务开一条分支，在上面小步提交。
3. 把分支 push 到远程，在网站上发起**合并请求**（GitHub 上叫 Pull Request）。
4. 同事审阅代码、提出意见，自动测试跑一遍；修改后再 push。
5. 审阅通过，合并进 main；大家再 pull，进入下一轮。

## 常见错误

- 很久才提交一次，一次塞进一堆不相关的改动。
- 把密码、密钥文件提交进仓库：一旦推送到远程，即使删掉，历史里也还在。用 `.gitignore` 文件列出不该提交的东西，比如 `.venv/`。
- 不先 pull 就开始改，推送时被拒绝，因为远程有你还没拿到的提交。
- 遇到冲突就慌：它只是请你在两个版本之间做选择。

### 自测

1. 改了 3 个文件但只想提交其中 1 个，怎么做？
2. 在 feature 分支上提交了 2 次，main 分支有变化吗？
3. `git push` 被拒绝，提示远程有新的提交，该先做什么？

答案：1. 只 `git add` 那一个文件，再 commit。2. 没有，直到合并之前 main 都保持不变。3. 先 `git pull` 把远程的提交拉下来合并（有冲突就解决），再 push。
""",
    },
}
