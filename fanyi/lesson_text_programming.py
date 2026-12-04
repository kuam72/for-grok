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
        "时间与空间复杂度": """## 秒表靠不住

同一个程序，在新电脑上跑 1 秒，在旧电脑上可能跑 5 秒；同一台电脑，处理 100 条数据和 100 万条数据，用时更是天差地别。所以说“这个算法要 0.3 秒”没有多大意义。真正有用的问题是：**数据量变成 10 倍时，用时变成几倍？**

为此，我们不数秒，而是数**基本操作的次数**（一次比较、一次加法、一次赋值），看它怎样随数据规模 n 增长。

## 大 O 记号

假设数出来某段代码要做 `T(n) = 3*n^2 + 5*n + 2` 次操作。n 很大时，`n^2` 这一项远远压过其他项，系数 3 也只是把时间放大固定的倍数，不改变增长的“形状”。于是只保留增长最快的一项、去掉系数，记作 **O(n^2)**，读作“大 O n 平方”，意思是“操作次数的增长不超过 n^2 的某个常数倍”。

通常说的复杂度指**最坏情况**：保证再倒霉也不会比这更慢。

## 常见的几种量级

<svg viewBox="0 0 620 300" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<line x1="70" y1="260" x2="552" y2="260" stroke="#1d2a25" stroke-width="2"/>
<line x1="70" y1="260" x2="70" y2="30" stroke="#1d2a25" stroke-width="2"/>
<text x="76" y="24" fill="#1d2a25">操作次数</text>
<text x="315" y="286" text-anchor="middle" fill="#1d2a25">数据规模 n →</text>
<polyline points="70,254 205,254 304,254 402,254 550,254" fill="none" stroke="#2f8f5b" stroke-width="2.5"/>
<polyline points="70,260 82,254 95,251 107,249 119,247 132,246 150,244 175,242 205,240 255,238 304,236 353,235 402,234 452,232 501,232 550,231" fill="none" stroke="#3a7bd5" stroke-width="2.5"/>
<polyline points="70,254 550,40" fill="none" stroke="#1d2a25" stroke-width="2.5"/>
<polyline points="70,260 76,255 82,249 88,242 95,234 101,225 107,216 113,206 119,196 125,186 132,175 138,163 144,152 150,140 156,128 162,116 168,103 175,90 181,77 187,64 193,51 198,40" fill="none" stroke="#d08a1d" stroke-width="2.5"/>
<polyline points="70,254 76,248 82,238 88,226 95,210 101,193 107,172 113,149 119,122 125,94 132,62 136,40" fill="none" stroke="#d0453a" stroke-width="2.5"/>
<polyline points="70,249 76,244 82,238 88,229 95,216 101,198 107,172 113,136 119,84 123,40" fill="none" stroke="#8a3ab9" stroke-width="2.5"/>
<text x="114" y="66" text-anchor="end" fill="#8a3ab9">O(2^n)</text>
<text x="142" y="44" fill="#d0453a">O(n^2)</text>
<text x="206" y="48" fill="#d08a1d">O(n log n)</text>
<text x="452" y="56" fill="#1d2a25">O(n)</text>
<text x="556" y="226" fill="#3a7bd5">O(log n)</text>
<text x="556" y="258" fill="#2f8f5b">O(1)</text>
<text x="240" y="212" fill="#1d2a25">n 稍一变大，上面几条就冲出图外</text>
</svg>

假设每秒能做 1 亿次基本操作，n = 1000000（一百万）时：

- **O(1) 常数**：按下标取列表元素、字典按键查值。不管数据多少，一步到位。
- **O(log n) 对数**：每次把范围减半，约 20 步。下一课的二分查找就是这样。
- **O(n) 线性**：求一个列表的和、用 `x in 列表` 查找，100 万次，0.01 秒。
- **O(n log n)**：好的排序算法，如 `sorted()`，约 2000 万次，0.2 秒。
- **O(n^2) 平方**：把每两个元素都比较一次，10^12 次，约 2.8 小时。
- **O(2^n) 指数**：列出 n 件物品的所有组合方式。n = 50 时已有约 10^15 种，要算 4 个月；n = 100 就算到宇宙终结也算不完。

可见量级的差别远比机器快慢重要：把 O(n^2) 换成 O(n log n)，比换一台快 100 倍的电脑管用得多。

## 怎样数出一段代码的复杂度

几条规则：

1. **一段接一段**：相加，然后只留最大的。O(n) 之后接 O(n^2)，整体是 O(n^2)。
2. **循环套循环**：相乘。外层 n 次、内层 n 次，就是 O(n^2)；内层固定 10 次，仍是 O(n)。
3. **每轮把规模减半**：O(log n)。
4. **别漏了函数内部的代价**：`x in 列表` 是 O(n)，`sorted` 是 O(n log n)，`列表.insert(0, x)` 要挪动所有元素，也是 O(n)。

例子：判断列表里有没有重复的数，两种写法：

```python
import random
import time

def has_dup_slow(nums):
    n = len(nums)
    for i in range(n):
        for j in range(i + 1, n):
            if nums[i] == nums[j]:
                return True
    return False

def has_dup_fast(nums):
    seen = set()
    for x in nums:
        if x in seen:
            return True
        seen.add(x)
    return False

for n in [1000, 2000, 4000]:
    nums = random.sample(range(10 ** 7), n)
    t0 = time.perf_counter()
    has_dup_slow(nums)
    t1 = time.perf_counter()
    has_dup_fast(nums)
    t2 = time.perf_counter()
    print(n, f"慢：{t1 - t0:.4f} 秒  快：{t2 - t1:.5f} 秒")
```

`random.sample` 取出 n 个互不相同的数，所以两个函数都要查到底。慢的版本两两比较，约 `n*(n-1)/2` 次，是 O(n^2)：n 每翻一倍，用时约变成 4 倍。快的版本每个数只看一次，集合的 `in` 和 `add` 都是 O(1)，整体 O(n)：n 翻倍，用时约翻倍。具体秒数因电脑而异，但这个倍数关系不变。

再看一个“减半”的循环：

```python
n = 1000000
steps = 0
while n > 1:
    n = n // 2
    steps += 1
print(steps)
```

打印 19：一百万只要减半 19 次就到 1，这就是 O(log n)。

## 空间复杂度

除了时间，还要看**额外占用多少内存**，用同样的记号。`has_dup_slow` 只用了几个变量，是 O(1)；`has_dup_fast` 的集合最多装下 n 个数，是 O(n)。快的版本是**用空间换时间**，这在编程中非常常见。

## 常见错误

- 只数循环层数，忘了循环里调用的函数本身也有代价：循环 n 次、每次 `x in 列表`，实际是 O(n^2)。
- 以为 O(n) 一定比 O(n^2) 快：n 很小时，常数和细节可能更重要，大 O 说的是 n 变大以后的趋势。
- 把 O(n) 理解成“正好 n 步”：它只说明增长的量级。

### 自测

1. `for i in range(n): for j in range(10): ...` 的时间复杂度是多少？
2. 某个 O(n^2) 算法处理 1000 条数据用 1 秒，处理 10000 条大约要多久？
3. `i = 1`，`while i < n: i = i * 2`，循环大约执行几次？

答案：1. O(n)，内层次数固定。2. 约 100 秒，n 变 10 倍，时间变 100 倍。3. 约 log2(n) 次，是 O(log n)。
""",
        "查找": """## 翻字典的智慧

在一本没有顺序的通讯录里找人，只能从第一页一页页往后翻。可是查字典时，没有人从第一页翻起：你会翻到中间，看看要找的字在前面还是后面，再翻到那一半的中间……因为字典是**按顺序排好的**。这两种做法就是两种基本的查找算法。

## 顺序查找

从头到尾逐个比较，找到就返回下标，找完都没有就返回 -1：

```python
def linear_search(a, target):
    for i in range(len(a)):
        if a[i] == target:
            return i
    return -1

print(linear_search([7, 3, 9, 3], 9), linear_search([7, 3, 9, 3], 5))
```

打印 `2 -1`。它对列表没有任何要求，乱序也行；但最坏要比较 n 次，平均约 n/2 次，是 O(n)。列表的 `in` 和 `index` 方法内部就是顺序查找。

## 二分查找

**前提：列表必须已经从小到大排好序。**

用两个下标 lo 和 hi 圈住“目标可能在的范围”，开始时是整个列表：

1. 取中间位置 `mid = (lo + hi) // 2`。
2. 若 `a[mid]` 等于目标，找到了。
3. 若 `a[mid]` 小于目标，目标只可能在右边：`lo = mid + 1`。
4. 若 `a[mid]` 大于目标，目标只可能在左边：`hi = mid - 1`。
5. 只要 `lo <= hi`，范围里还有元素，就回到第 1 步；否则说明找不到。

```python
def binary_search(a, target):
    lo, hi = 0, len(a) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if a[mid] == target:
            return mid
        elif a[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1

a = [3, 8, 15, 21, 29, 37, 44, 52, 60, 71, 85]
print(binary_search(a, 52), binary_search(a, 30))
```

`lo, hi = 0, len(a) - 1` 是同时给两个变量赋值。程序打印 `7 -1`。

## 手工走一遍

在上面 11 个数里找 52：

<svg viewBox="0 0 600 325" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<text x="20" y="22" fill="#1d2a25">在有序列表中找 52：每次比较 mid，排除一半（灰色）</text>
<text x="20" y="76" fill="#1d2a25">第1次</text>
<rect x="90" y="50" width="44" height="36" fill="#ffffff" stroke="#1d2a25"/>
<text x="112" y="73" text-anchor="middle" fill="#1d2a25">3</text>
<rect x="134" y="50" width="44" height="36" fill="#ffffff" stroke="#1d2a25"/>
<text x="156" y="73" text-anchor="middle" fill="#1d2a25">8</text>
<rect x="178" y="50" width="44" height="36" fill="#ffffff" stroke="#1d2a25"/>
<text x="200" y="73" text-anchor="middle" fill="#1d2a25">15</text>
<rect x="222" y="50" width="44" height="36" fill="#ffffff" stroke="#1d2a25"/>
<text x="244" y="73" text-anchor="middle" fill="#1d2a25">21</text>
<rect x="266" y="50" width="44" height="36" fill="#ffffff" stroke="#1d2a25"/>
<text x="288" y="73" text-anchor="middle" fill="#1d2a25">29</text>
<rect x="310" y="50" width="44" height="36" fill="#d08a1d" fill-opacity="0.45" stroke="#1d2a25"/>
<text x="332" y="73" text-anchor="middle" fill="#1d2a25">37</text>
<rect x="354" y="50" width="44" height="36" fill="#ffffff" stroke="#1d2a25"/>
<text x="376" y="73" text-anchor="middle" fill="#1d2a25">44</text>
<rect x="398" y="50" width="44" height="36" fill="#ffffff" stroke="#1d2a25"/>
<text x="420" y="73" text-anchor="middle" fill="#1d2a25">52</text>
<rect x="442" y="50" width="44" height="36" fill="#ffffff" stroke="#1d2a25"/>
<text x="464" y="73" text-anchor="middle" fill="#1d2a25">60</text>
<rect x="486" y="50" width="44" height="36" fill="#ffffff" stroke="#1d2a25"/>
<text x="508" y="73" text-anchor="middle" fill="#1d2a25">71</text>
<rect x="530" y="50" width="44" height="36" fill="#ffffff" stroke="#1d2a25"/>
<text x="552" y="73" text-anchor="middle" fill="#1d2a25">85</text>
<text x="112" y="102" text-anchor="middle" font-size="13" fill="#3a7bd5">lo</text>
<text x="552" y="102" text-anchor="middle" font-size="13" fill="#3a7bd5">hi</text>
<text x="332" y="102" text-anchor="middle" font-size="13" fill="#3a7bd5">mid</text>
<text x="20" y="138" fill="#1d2a25">第2次</text>
<rect x="90" y="112" width="44" height="36" fill="#e4e4e4" stroke="#1d2a25"/>
<text x="112" y="135" text-anchor="middle" fill="#9a9a9a">3</text>
<rect x="134" y="112" width="44" height="36" fill="#e4e4e4" stroke="#1d2a25"/>
<text x="156" y="135" text-anchor="middle" fill="#9a9a9a">8</text>
<rect x="178" y="112" width="44" height="36" fill="#e4e4e4" stroke="#1d2a25"/>
<text x="200" y="135" text-anchor="middle" fill="#9a9a9a">15</text>
<rect x="222" y="112" width="44" height="36" fill="#e4e4e4" stroke="#1d2a25"/>
<text x="244" y="135" text-anchor="middle" fill="#9a9a9a">21</text>
<rect x="266" y="112" width="44" height="36" fill="#e4e4e4" stroke="#1d2a25"/>
<text x="288" y="135" text-anchor="middle" fill="#9a9a9a">29</text>
<rect x="310" y="112" width="44" height="36" fill="#e4e4e4" stroke="#1d2a25"/>
<text x="332" y="135" text-anchor="middle" fill="#9a9a9a">37</text>
<rect x="354" y="112" width="44" height="36" fill="#ffffff" stroke="#1d2a25"/>
<text x="376" y="135" text-anchor="middle" fill="#1d2a25">44</text>
<rect x="398" y="112" width="44" height="36" fill="#ffffff" stroke="#1d2a25"/>
<text x="420" y="135" text-anchor="middle" fill="#1d2a25">52</text>
<rect x="442" y="112" width="44" height="36" fill="#d08a1d" fill-opacity="0.45" stroke="#1d2a25"/>
<text x="464" y="135" text-anchor="middle" fill="#1d2a25">60</text>
<rect x="486" y="112" width="44" height="36" fill="#ffffff" stroke="#1d2a25"/>
<text x="508" y="135" text-anchor="middle" fill="#1d2a25">71</text>
<rect x="530" y="112" width="44" height="36" fill="#ffffff" stroke="#1d2a25"/>
<text x="552" y="135" text-anchor="middle" fill="#1d2a25">85</text>
<text x="376" y="164" text-anchor="middle" font-size="13" fill="#3a7bd5">lo</text>
<text x="552" y="164" text-anchor="middle" font-size="13" fill="#3a7bd5">hi</text>
<text x="464" y="164" text-anchor="middle" font-size="13" fill="#3a7bd5">mid</text>
<text x="20" y="200" fill="#1d2a25">第3次</text>
<rect x="90" y="174" width="44" height="36" fill="#e4e4e4" stroke="#1d2a25"/>
<text x="112" y="197" text-anchor="middle" fill="#9a9a9a">3</text>
<rect x="134" y="174" width="44" height="36" fill="#e4e4e4" stroke="#1d2a25"/>
<text x="156" y="197" text-anchor="middle" fill="#9a9a9a">8</text>
<rect x="178" y="174" width="44" height="36" fill="#e4e4e4" stroke="#1d2a25"/>
<text x="200" y="197" text-anchor="middle" fill="#9a9a9a">15</text>
<rect x="222" y="174" width="44" height="36" fill="#e4e4e4" stroke="#1d2a25"/>
<text x="244" y="197" text-anchor="middle" fill="#9a9a9a">21</text>
<rect x="266" y="174" width="44" height="36" fill="#e4e4e4" stroke="#1d2a25"/>
<text x="288" y="197" text-anchor="middle" fill="#9a9a9a">29</text>
<rect x="310" y="174" width="44" height="36" fill="#e4e4e4" stroke="#1d2a25"/>
<text x="332" y="197" text-anchor="middle" fill="#9a9a9a">37</text>
<rect x="354" y="174" width="44" height="36" fill="#d08a1d" fill-opacity="0.45" stroke="#1d2a25"/>
<text x="376" y="197" text-anchor="middle" fill="#1d2a25">44</text>
<rect x="398" y="174" width="44" height="36" fill="#ffffff" stroke="#1d2a25"/>
<text x="420" y="197" text-anchor="middle" fill="#1d2a25">52</text>
<rect x="442" y="174" width="44" height="36" fill="#e4e4e4" stroke="#1d2a25"/>
<text x="464" y="197" text-anchor="middle" fill="#9a9a9a">60</text>
<rect x="486" y="174" width="44" height="36" fill="#e4e4e4" stroke="#1d2a25"/>
<text x="508" y="197" text-anchor="middle" fill="#9a9a9a">71</text>
<rect x="530" y="174" width="44" height="36" fill="#e4e4e4" stroke="#1d2a25"/>
<text x="552" y="197" text-anchor="middle" fill="#9a9a9a">85</text>
<text x="376" y="226" text-anchor="middle" font-size="13" fill="#3a7bd5">lo=mid</text>
<text x="420" y="226" text-anchor="middle" font-size="13" fill="#3a7bd5">hi</text>
<text x="20" y="262" fill="#1d2a25">第4次</text>
<rect x="90" y="236" width="44" height="36" fill="#e4e4e4" stroke="#1d2a25"/>
<text x="112" y="259" text-anchor="middle" fill="#9a9a9a">3</text>
<rect x="134" y="236" width="44" height="36" fill="#e4e4e4" stroke="#1d2a25"/>
<text x="156" y="259" text-anchor="middle" fill="#9a9a9a">8</text>
<rect x="178" y="236" width="44" height="36" fill="#e4e4e4" stroke="#1d2a25"/>
<text x="200" y="259" text-anchor="middle" fill="#9a9a9a">15</text>
<rect x="222" y="236" width="44" height="36" fill="#e4e4e4" stroke="#1d2a25"/>
<text x="244" y="259" text-anchor="middle" fill="#9a9a9a">21</text>
<rect x="266" y="236" width="44" height="36" fill="#e4e4e4" stroke="#1d2a25"/>
<text x="288" y="259" text-anchor="middle" fill="#9a9a9a">29</text>
<rect x="310" y="236" width="44" height="36" fill="#e4e4e4" stroke="#1d2a25"/>
<text x="332" y="259" text-anchor="middle" fill="#9a9a9a">37</text>
<rect x="354" y="236" width="44" height="36" fill="#e4e4e4" stroke="#1d2a25"/>
<text x="376" y="259" text-anchor="middle" fill="#9a9a9a">44</text>
<rect x="398" y="236" width="44" height="36" fill="#2f8f5b" fill-opacity="0.45" stroke="#1d2a25"/>
<text x="420" y="259" text-anchor="middle" fill="#1d2a25">52</text>
<rect x="442" y="236" width="44" height="36" fill="#e4e4e4" stroke="#1d2a25"/>
<text x="464" y="259" text-anchor="middle" fill="#9a9a9a">60</text>
<rect x="486" y="236" width="44" height="36" fill="#e4e4e4" stroke="#1d2a25"/>
<text x="508" y="259" text-anchor="middle" fill="#9a9a9a">71</text>
<rect x="530" y="236" width="44" height="36" fill="#e4e4e4" stroke="#1d2a25"/>
<text x="552" y="259" text-anchor="middle" fill="#9a9a9a">85</text>
<text x="420" y="288" text-anchor="middle" font-size="13" fill="#3a7bd5">lo=hi=mid</text>
<text x="90" y="316" fill="#2f8f5b">第 4 次：a[7] = 52，找到；11 个元素最多比较 4 次</text>
</svg>

再找一个不存在的数 30：

1. lo = 0，hi = 10，mid = 5，a[5] = 37 > 30，hi = 4。
2. lo = 0，hi = 4，mid = 2，a[2] = 15 < 30，lo = 3。
3. lo = 3，hi = 4，mid = 3，a[3] = 21 < 30，lo = 4。
4. lo = 4，hi = 4，mid = 4，a[4] = 29 < 30，lo = 5。
5. 此时 lo = 5 > hi = 4，范围空了，返回 -1。

每比较一次，范围就缩小一半，所以最多比较约 `log2(n) + 1` 次：11 个数最多 4 次，100 万个数最多 20 次，10 亿个数最多 30 次。这就是上一课说的 O(log n)。

## 常见的边界错误

二分查找思路简单，却以“很难一次写对”出名，错误几乎都在边界上：

- **循环条件写成 `lo < hi`**：当范围只剩一个元素（lo 等于 hi）时就退出了，这个元素没被检查。
- **写成 `lo = mid` 或 `hi = mid`**：mid 已经检查过，不排除它，范围可能再也缩不小，陷入死循环。比如 lo = 3、hi = 4 时 mid = 3，`lo = mid` 后还是 3。
- **hi 的初值混乱**：这里约定 hi 是最后一个**有效**下标 `len(a) - 1`。另一种写法约定 hi 是 `len(a)`（不含），那么条件和更新方式都要相应改变，两种约定不能混用。
- **忘了前提**：对没排序的列表做二分查找，不会报错，只会悄悄给出错误的结果。

写完后用边界情况测一测：空列表、只有一个元素、目标是第一个或最后一个、目标比所有数都小或都大。

## 实际怎么用

Python 自带 `bisect` 模块：`bisect.bisect_left(a, x)` 用二分法找出 x 在有序列表 a 中应该插入的位置，比自己写更可靠。

要不要为了二分查找先排序？排序一次要 O(n log n)。只查一次的话，直接顺序查找 O(n) 更划算；要反复查很多次，先排一次序就值得了。如果只是判断“在不在”，用上一阶段学的集合或字典更快，平均 O(1)。

### 自测

1. 在 [2, 4, 6, 8, 10, 12, 14] 中二分查找 6，第一次的 mid 是几？共比较几次？
2. 1024 个有序元素，二分查找最多比较几次？
3. 对 [5, 1, 4, 2, 3] 直接二分查找 1，会怎样？

答案：1. mid = 3（a[3] = 8 > 6，hi = 2）；第二次 mid = 1（4 < 6，lo = 2）；第三次 mid = 2，找到。共 3 次。2. 11 次（log2(1024) = 10，再加 1）。3. 列表无序，前提不成立：mid = 2 时 a[2] = 4 > 1，于是去左半边找 [5, 1]，接着 mid = 0，5 > 1，范围缩成空，返回 -1。1 明明在列表里，却报告找不到。
""",
        "排序": """## 为什么要排序

排行榜、按价格从低到高、通讯录按姓名……排好序的数据人看着方便，程序用着也方便：上一课的二分查找就要求先排序；找重复、找中位数，排序后都变得简单。排序是被研究得最透彻的一类算法。

## 三种简单排序

都把列表分成“已排好”和“未排好”两部分，每一轮让已排好的部分多一个元素。

- **冒泡排序**：从左到右比较相邻两个数，左边大就交换，一趟下来最大的数“沉”到最右边。下面的例题会一步步演示。
- **选择排序**：每一轮在未排好的部分里**选出最小的**，和未排好部分的第一个交换。
- **插入排序**：像打牌时理手里的牌，每次拿起下一张，**插进**左边已经排好的牌中合适的位置。

```python
def selection_sort(a):
    n = len(a)
    for i in range(n - 1):
        m = i
        for j in range(i + 1, n):
            if a[j] < a[m]:
                m = j
        a[i], a[m] = a[m], a[i]

def insertion_sort(a):
    for i in range(1, len(a)):
        card = a[i]
        j = i - 1
        while j >= 0 and a[j] > card:
            a[j + 1] = a[j]
            j -= 1
        a[j + 1] = card

x = [5, 2, 4, 6, 1, 3]
y = x[:]
selection_sort(x)
insertion_sort(y)
print(x, y)
```

`a[i], a[m] = a[m], a[i]` 一句交换两个元素。插入排序里，比 card 大的元素依次右移一格，腾出位置放 card。两个函数直接修改传进来的列表，打印两遍 `[1, 2, 3, 4, 5, 6]`。

<svg viewBox="0 0 600 300" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<text x="20" y="22" fill="#1d2a25">插入排序：左边绿色部分始终有序，每轮把下一张“牌”插进去</text>
<text x="20" y="61" fill="#1d2a25">开始</text>
<rect x="90" y="38" width="44" height="34" fill="#ffffff" stroke="#1d2a25" stroke-width="1"/>
<text x="112" y="60" text-anchor="middle" fill="#1d2a25">5</text>
<rect x="134" y="38" width="44" height="34" fill="#ffffff" stroke="#1d2a25" stroke-width="1"/>
<text x="156" y="60" text-anchor="middle" fill="#1d2a25">2</text>
<rect x="178" y="38" width="44" height="34" fill="#ffffff" stroke="#1d2a25" stroke-width="1"/>
<text x="200" y="60" text-anchor="middle" fill="#1d2a25">4</text>
<rect x="222" y="38" width="44" height="34" fill="#ffffff" stroke="#1d2a25" stroke-width="1"/>
<text x="244" y="60" text-anchor="middle" fill="#1d2a25">6</text>
<rect x="266" y="38" width="44" height="34" fill="#ffffff" stroke="#1d2a25" stroke-width="1"/>
<text x="288" y="60" text-anchor="middle" fill="#1d2a25">1</text>
<rect x="310" y="38" width="44" height="34" fill="#ffffff" stroke="#1d2a25" stroke-width="1"/>
<text x="332" y="60" text-anchor="middle" fill="#1d2a25">3</text>
<text x="370" y="61" fill="#d0453a"></text>
<text x="20" y="103" fill="#1d2a25">第1轮</text>
<rect x="90" y="80" width="44" height="34" fill="#2f8f5b" fill-opacity="0.25" stroke="#d0453a" stroke-width="3"/>
<text x="112" y="102" text-anchor="middle" fill="#1d2a25">2</text>
<rect x="134" y="80" width="44" height="34" fill="#2f8f5b" fill-opacity="0.25" stroke="#1d2a25" stroke-width="1"/>
<text x="156" y="102" text-anchor="middle" fill="#1d2a25">5</text>
<rect x="178" y="80" width="44" height="34" fill="#ffffff" stroke="#1d2a25" stroke-width="1"/>
<text x="200" y="102" text-anchor="middle" fill="#1d2a25">4</text>
<rect x="222" y="80" width="44" height="34" fill="#ffffff" stroke="#1d2a25" stroke-width="1"/>
<text x="244" y="102" text-anchor="middle" fill="#1d2a25">6</text>
<rect x="266" y="80" width="44" height="34" fill="#ffffff" stroke="#1d2a25" stroke-width="1"/>
<text x="288" y="102" text-anchor="middle" fill="#1d2a25">1</text>
<rect x="310" y="80" width="44" height="34" fill="#ffffff" stroke="#1d2a25" stroke-width="1"/>
<text x="332" y="102" text-anchor="middle" fill="#1d2a25">3</text>
<text x="370" y="103" fill="#d0453a">2 插到 5 前面</text>
<text x="20" y="145" fill="#1d2a25">第2轮</text>
<rect x="90" y="122" width="44" height="34" fill="#2f8f5b" fill-opacity="0.25" stroke="#1d2a25" stroke-width="1"/>
<text x="112" y="144" text-anchor="middle" fill="#1d2a25">2</text>
<rect x="134" y="122" width="44" height="34" fill="#2f8f5b" fill-opacity="0.25" stroke="#d0453a" stroke-width="3"/>
<text x="156" y="144" text-anchor="middle" fill="#1d2a25">4</text>
<rect x="178" y="122" width="44" height="34" fill="#2f8f5b" fill-opacity="0.25" stroke="#1d2a25" stroke-width="1"/>
<text x="200" y="144" text-anchor="middle" fill="#1d2a25">5</text>
<rect x="222" y="122" width="44" height="34" fill="#ffffff" stroke="#1d2a25" stroke-width="1"/>
<text x="244" y="144" text-anchor="middle" fill="#1d2a25">6</text>
<rect x="266" y="122" width="44" height="34" fill="#ffffff" stroke="#1d2a25" stroke-width="1"/>
<text x="288" y="144" text-anchor="middle" fill="#1d2a25">1</text>
<rect x="310" y="122" width="44" height="34" fill="#ffffff" stroke="#1d2a25" stroke-width="1"/>
<text x="332" y="144" text-anchor="middle" fill="#1d2a25">3</text>
<text x="370" y="145" fill="#d0453a">4 插到 5 前面</text>
<text x="20" y="187" fill="#1d2a25">第3轮</text>
<rect x="90" y="164" width="44" height="34" fill="#2f8f5b" fill-opacity="0.25" stroke="#1d2a25" stroke-width="1"/>
<text x="112" y="186" text-anchor="middle" fill="#1d2a25">2</text>
<rect x="134" y="164" width="44" height="34" fill="#2f8f5b" fill-opacity="0.25" stroke="#1d2a25" stroke-width="1"/>
<text x="156" y="186" text-anchor="middle" fill="#1d2a25">4</text>
<rect x="178" y="164" width="44" height="34" fill="#2f8f5b" fill-opacity="0.25" stroke="#1d2a25" stroke-width="1"/>
<text x="200" y="186" text-anchor="middle" fill="#1d2a25">5</text>
<rect x="222" y="164" width="44" height="34" fill="#2f8f5b" fill-opacity="0.25" stroke="#d0453a" stroke-width="3"/>
<text x="244" y="186" text-anchor="middle" fill="#1d2a25">6</text>
<rect x="266" y="164" width="44" height="34" fill="#ffffff" stroke="#1d2a25" stroke-width="1"/>
<text x="288" y="186" text-anchor="middle" fill="#1d2a25">1</text>
<rect x="310" y="164" width="44" height="34" fill="#ffffff" stroke="#1d2a25" stroke-width="1"/>
<text x="332" y="186" text-anchor="middle" fill="#1d2a25">3</text>
<text x="370" y="187" fill="#d0453a">6 不用动</text>
<text x="20" y="229" fill="#1d2a25">第4轮</text>
<rect x="90" y="206" width="44" height="34" fill="#2f8f5b" fill-opacity="0.25" stroke="#d0453a" stroke-width="3"/>
<text x="112" y="228" text-anchor="middle" fill="#1d2a25">1</text>
<rect x="134" y="206" width="44" height="34" fill="#2f8f5b" fill-opacity="0.25" stroke="#1d2a25" stroke-width="1"/>
<text x="156" y="228" text-anchor="middle" fill="#1d2a25">2</text>
<rect x="178" y="206" width="44" height="34" fill="#2f8f5b" fill-opacity="0.25" stroke="#1d2a25" stroke-width="1"/>
<text x="200" y="228" text-anchor="middle" fill="#1d2a25">4</text>
<rect x="222" y="206" width="44" height="34" fill="#2f8f5b" fill-opacity="0.25" stroke="#1d2a25" stroke-width="1"/>
<text x="244" y="228" text-anchor="middle" fill="#1d2a25">5</text>
<rect x="266" y="206" width="44" height="34" fill="#2f8f5b" fill-opacity="0.25" stroke="#1d2a25" stroke-width="1"/>
<text x="288" y="228" text-anchor="middle" fill="#1d2a25">6</text>
<rect x="310" y="206" width="44" height="34" fill="#ffffff" stroke="#1d2a25" stroke-width="1"/>
<text x="332" y="228" text-anchor="middle" fill="#1d2a25">3</text>
<text x="370" y="229" fill="#d0453a">1 插到最前面</text>
<text x="20" y="271" fill="#1d2a25">第5轮</text>
<rect x="90" y="248" width="44" height="34" fill="#2f8f5b" fill-opacity="0.25" stroke="#1d2a25" stroke-width="1"/>
<text x="112" y="270" text-anchor="middle" fill="#1d2a25">1</text>
<rect x="134" y="248" width="44" height="34" fill="#2f8f5b" fill-opacity="0.25" stroke="#1d2a25" stroke-width="1"/>
<text x="156" y="270" text-anchor="middle" fill="#1d2a25">2</text>
<rect x="178" y="248" width="44" height="34" fill="#2f8f5b" fill-opacity="0.25" stroke="#d0453a" stroke-width="3"/>
<text x="200" y="270" text-anchor="middle" fill="#1d2a25">3</text>
<rect x="222" y="248" width="44" height="34" fill="#2f8f5b" fill-opacity="0.25" stroke="#1d2a25" stroke-width="1"/>
<text x="244" y="270" text-anchor="middle" fill="#1d2a25">4</text>
<rect x="266" y="248" width="44" height="34" fill="#2f8f5b" fill-opacity="0.25" stroke="#1d2a25" stroke-width="1"/>
<text x="288" y="270" text-anchor="middle" fill="#1d2a25">5</text>
<rect x="310" y="248" width="44" height="34" fill="#2f8f5b" fill-opacity="0.25" stroke="#1d2a25" stroke-width="1"/>
<text x="332" y="270" text-anchor="middle" fill="#1d2a25">6</text>
<text x="370" y="271" fill="#d0453a">3 插到 2 后面</text>
</svg>

这三种排序都有两层循环，最坏是 O(n^2)。插入排序有个优点：数据已经**基本有序**时，内层 while 几乎不动，接近 O(n)。

## 归并排序

思路：把列表从中间分成两半，分别排好序，再把两个有序的半边**合并**起来。每一半又可以继续对半分，直到只剩 1 个元素（1 个元素自然是有序的）。

合并两个有序列表很容易：比较两边的第一个，较小的拿出来放进结果，重复下去：

```python
def merge(left, right):
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    return result + left[i:] + right[j:]

print(merge([3, 27, 38, 43], [9, 10, 82]))
```

打印 `[3, 9, 10, 27, 38, 43, 82]`。一边拿完后，另一边剩下的已经有序，直接接在后面。“一直对半分下去”要用到函数调用自己，学完下一课的递归后，在“分治”一课写出完整的归并排序。它总共要对半分约 log2(n) 层，每层合并共处理 n 个元素，所以是 **O(n log n)**，而且最坏也是这样；代价是合并时需要 O(n) 的额外空间。

## 快速排序

思路：从列表中挑一个数作为**基准**（pivot），把比它小的放左边、比它大的放右边，基准就落在了最终位置；然后对左右两部分用同样的办法继续排。

例如 [5, 2, 8, 1, 9, 3] 以 5 为基准，分成 [2, 1, 3]、5、[8, 9]，再分别处理两边。

基准选得好、每次大致平分时是 O(n log n)，而且不需要额外的列表、常数很小，实际中往往最快。但如果每次都选到最小或最大的数（比如对已经排好序的列表总是选第一个），两边一边空一边满，就退化成 O(n^2)。所以实际实现会随机选基准，或者取几个数的中间值。

## 快慢对比

对 100 万个数排序，按每秒 1 亿次操作估算：

- 冒泡、选择、插入：O(n^2)，约 10^12 次，要几个小时。
- 归并、快速：O(n log n)，约 2×10^7 次，不到 1 秒。

## 实际中直接用语言自带的排序

自己写排序是为了理解原理。真正写程序时，用 Python 自带的：

```python
nums = [5, 2, 9, 1]
nums.sort()
print(nums, sorted([3, 1, 2], reverse=True))
students = [("小明", 88), ("小红", 95), ("小刚", 88), ("小丽", 72)]
print(sorted(students, key=lambda s: s[1], reverse=True))
print(sorted(["banana", "Apple", "cherry"], key=str.lower))
```

- `列表.sort()` 原地排序，不返回新列表；`sorted(...)` 返回一个新列表，原来的不动。`reverse=True` 从大到小。
- 圆括号括起的一组值 `("小明", 88)` 叫**元组**，像一个不能修改的小列表。`key` 告诉 sorted “按什么比较”：`lambda s: s[1]` 是一个没有名字的小函数，相当于 `def f(s): return s[1]`，即按成绩比较。
- Python 的排序是**稳定的**：成绩相同的小明和小刚，保持原来的先后顺序。结果是小红、小明、小刚、小丽。
- 它用的是一种叫 Timsort 的算法，结合了归并和插入排序，最坏 O(n log n)，对基本有序的数据特别快。

## 常见错误

- 写 `nums = nums.sort()`：sort 返回 None，nums 就丢了。
- 对数字字符串排序：`sorted(["10", "9", "100"])` 得到 `['10', '100', '9']`，因为字符串是逐个字符比较的。应先转成数，或用 `key=int`。
- 列表里混着数字和字符串，排序时报 TypeError。

### 自测

1. 用选择排序处理 [4, 1, 3, 2]，第一轮结束后列表是什么？
2. 哪种简单排序在数据基本有序时特别快？
3. 已有序的列表 [1, 2, 3, 4, 5, 6, 7, 8]，快速排序每次都选第一个数作基准，会怎样？

答案：1. [1, 4, 3, 2]，最小的 1 与第一个位置的 4 交换。2. 插入排序。3. 每次左边为空、右边只少一个，要分 n 层，退化成 O(n^2)。
""",
        "递归": """## 套娃里的套娃

打开一个俄罗斯套娃，里面是一个小一号的套娃；再打开，又是一个更小的……直到最小的那个打不开了。很多问题也有这种结构：**大问题里包含一个同样形状、但小一号的问题**。解决这类问题最自然的写法，就是让函数调用它自己，这叫**递归**。

## 函数调用自己：阶乘

n 的阶乘 `n! = n × (n-1) × … × 1`，例如 4! = 24。换个角度看：`n! = n × (n-1)!`——要算 n!，先算出小一号的 (n-1)!，再乘以 n。

```python
def fact(n):
    if n <= 1:
        return 1
    return n * fact(n - 1)

print(fact(4), fact(10))
```

打印 `24 3628800`。

## 必须有终止条件

上面的 `if n <= 1: return 1` 叫**终止条件**（基本情况）：问题小到可以直接给出答案，不再调用自己。写递归要同时满足两条：

1. **有终止条件**；
2. **每次调用都更接近它**：fact(n) 调用 fact(n - 1)，n 一路减小，必然到达 1。

缺了任何一条，函数就会无穷无尽地调用下去。

## 调用栈：一层层展开，再一层层返回

每次调用函数，Python 都为这次调用开一块新的“工作区”，记下它自己的参数和局部变量，以及“算完后回到哪里”。这些工作区像盘子一样叠在一起，叫**调用栈**——正是前面学的栈：最后开始的调用最先结束。

```python
def show(n):
    if n == 0:
        print("到底了")
        return
    print("进入", n)
    show(n - 1)
    print("返回", n)

show(3)
```

输出依次是：进入 3、进入 2、进入 1、到底了、返回 1、返回 2、返回 3。调用 show(3) 时，它还没执行完就去调用 show(2)，于是 show(3) 的工作区留在栈里等着；show(2) 又等着 show(1)……最深处有 4 层。show(0) 返回后，栈顶弹出，show(1) 从刚才停下的地方继续，打印“返回 1”，再弹出……每一层的 n 互不干扰，因为各在各的工作区里。

## 斐波那契数列

0, 1, 1, 2, 3, 5, 8, 13……从第三项起，每一项等于前两项之和。定义本身就是递归的：

```python
def fib(n):
    if n <= 1:
        return n
    return fib(n - 1) + fib(n - 2)

print([fib(i) for i in range(10)])
```

打印 `[0, 1, 1, 2, 3, 5, 8, 13, 21, 34]`。这里 fib(0) = 0、fib(1) = 1 是终止条件。代码简洁优美，但有个大问题：

<svg viewBox="0 0 600 312" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<line x1="86" y1="208" x2="50" y2="264" stroke="#1d2a25" stroke-width="1.5"/>
<line x1="86" y1="208" x2="121" y2="264" stroke="#1d2a25" stroke-width="1.5"/>
<line x1="139" y1="152" x2="86" y2="208" stroke="#1d2a25" stroke-width="1.5"/>
<line x1="139" y1="152" x2="192" y2="208" stroke="#1d2a25" stroke-width="1.5"/>
<line x1="298" y1="152" x2="263" y2="208" stroke="#1d2a25" stroke-width="1.5"/>
<line x1="298" y1="152" x2="334" y2="208" stroke="#1d2a25" stroke-width="1.5"/>
<line x1="219" y1="96" x2="139" y2="152" stroke="#1d2a25" stroke-width="1.5"/>
<line x1="219" y1="96" x2="298" y2="152" stroke="#1d2a25" stroke-width="1.5"/>
<line x1="440" y1="152" x2="405" y2="208" stroke="#1d2a25" stroke-width="1.5"/>
<line x1="440" y1="152" x2="476" y2="208" stroke="#1d2a25" stroke-width="1.5"/>
<line x1="494" y1="96" x2="440" y2="152" stroke="#1d2a25" stroke-width="1.5"/>
<line x1="494" y1="96" x2="547" y2="152" stroke="#1d2a25" stroke-width="1.5"/>
<line x1="356" y1="40" x2="219" y2="96" stroke="#1d2a25" stroke-width="1.5"/>
<line x1="356" y1="40" x2="494" y2="96" stroke="#1d2a25" stroke-width="1.5"/>
<rect x="329" y="27" width="54" height="26" rx="13" fill="#ffffff" stroke="#1d2a25"/>
<text x="356" y="45" text-anchor="middle" fill="#1d2a25">fib(5)</text>
<rect x="192" y="83" width="54" height="26" rx="13" fill="#ffffff" stroke="#1d2a25"/>
<text x="219" y="101" text-anchor="middle" fill="#1d2a25">fib(4)</text>
<rect x="112" y="139" width="54" height="26" rx="13" fill="#d6e4f7" stroke="#1d2a25"/>
<text x="139" y="157" text-anchor="middle" fill="#1d2a25">fib(3)</text>
<rect x="58" y="195" width="54" height="26" rx="13" fill="#f6e3c4" stroke="#1d2a25"/>
<text x="86" y="213" text-anchor="middle" fill="#1d2a25">fib(2)</text>
<rect x="23" y="251" width="54" height="26" rx="13" fill="#ffffff" stroke="#1d2a25"/>
<text x="50" y="269" text-anchor="middle" fill="#1d2a25">fib(1)</text>
<rect x="94" y="251" width="54" height="26" rx="13" fill="#ffffff" stroke="#1d2a25"/>
<text x="121" y="269" text-anchor="middle" fill="#1d2a25">fib(0)</text>
<rect x="165" y="195" width="54" height="26" rx="13" fill="#ffffff" stroke="#1d2a25"/>
<text x="192" y="213" text-anchor="middle" fill="#1d2a25">fib(1)</text>
<rect x="272" y="139" width="54" height="26" rx="13" fill="#f6e3c4" stroke="#1d2a25"/>
<text x="298" y="157" text-anchor="middle" fill="#1d2a25">fib(2)</text>
<rect x="236" y="195" width="54" height="26" rx="13" fill="#ffffff" stroke="#1d2a25"/>
<text x="263" y="213" text-anchor="middle" fill="#1d2a25">fib(1)</text>
<rect x="307" y="195" width="54" height="26" rx="13" fill="#ffffff" stroke="#1d2a25"/>
<text x="334" y="213" text-anchor="middle" fill="#1d2a25">fib(0)</text>
<rect x="467" y="83" width="54" height="26" rx="13" fill="#d6e4f7" stroke="#1d2a25"/>
<text x="494" y="101" text-anchor="middle" fill="#1d2a25">fib(3)</text>
<rect x="414" y="139" width="54" height="26" rx="13" fill="#f6e3c4" stroke="#1d2a25"/>
<text x="440" y="157" text-anchor="middle" fill="#1d2a25">fib(2)</text>
<rect x="378" y="195" width="54" height="26" rx="13" fill="#ffffff" stroke="#1d2a25"/>
<text x="405" y="213" text-anchor="middle" fill="#1d2a25">fib(1)</text>
<rect x="449" y="195" width="54" height="26" rx="13" fill="#ffffff" stroke="#1d2a25"/>
<text x="476" y="213" text-anchor="middle" fill="#1d2a25">fib(0)</text>
<rect x="520" y="139" width="54" height="26" rx="13" fill="#ffffff" stroke="#1d2a25"/>
<text x="547" y="157" text-anchor="middle" fill="#1d2a25">fib(1)</text>
<text x="20" y="300" fill="#1d2a25">fib(5) 共调用 15 次：fib(3) 算了 2 次（蓝），fib(2) 算了 3 次（橙）</text>
</svg>

每次调用分出两个调用，同一个值被反复计算。fib(30) 要调用 2692537 次，fib(50) 在普通电脑上要算几个小时，调用次数大约按 1.6 的 n 次方增长。改用循环，从小往大推，只需 n 步：

```python
def fib_loop(n):
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a

print(fib_loop(50))
```

`a, b = b, a + b` 同时更新两个变量：右边先全部算好，再一起赋值。打印 12586269025，瞬间完成。`_` 是一个普通的变量名，习惯上表示“这个值用不到”。“把算过的结果记下来”的思路，后面学动态规划时会系统地讲。

## 递归太深的问题

调用栈占内存，不能无限长。Python 默认最多大约 1000 层，超过就报错：

```python
def count_down(n):
    if n == 0:
        return 0
    return count_down(n - 1)

try:
    count_down(5000)
except RecursionError as e:
    print("出错：", e)
```

打印“出错： maximum recursion depth exceeded”。所以：

- 递归层数会随数据线性增长时（比如对长列表一个个递归），最好改成循环。
- 每次把问题**减半**的递归，层数只有 log2(n)，100 万的数据也才 20 层，不用担心。
- `sys.setrecursionlimit` 可以调高上限，但调得太高可能让程序直接崩溃，不推荐依赖它。

## 常见错误

- 忘了终止条件，或者参数没有朝终止条件变化，如 `fact(n)` 里写成 `fact(n)` 或 `fact(n + 1)`。
- 只调用了递归却没有 `return` 它的结果，上层拿到的是 None。
- 把会重复计算大量子问题的递归直接用在大数据上，慢到无法接受。

### 自测

1. `def f(n): return 0 if n == 0 else n + f(n - 1)`，f(4) 是多少？
2. 调用 fact(5) 时，调用栈最深有几层？
3. 用上面的 fib 计算 fib(4)，fib(2) 被调用了几次？

答案：1. 4 + 3 + 2 + 1 + 0 = 10。2. 5 层：fact(5) 到 fact(1)。3. 2 次（一次来自 fib(4) 调用的 fib(3)，一次是 fib(4) 直接调用的 fib(2)）。
""",
        "分治": """## 一个人排不完，分给大家

老师要把 1000 份试卷按分数排好。一个人排太慢，于是分给两个助教各 500 份；助教又各分给两个学生……每个人只排一小叠，排好后再两两合并成一大叠。这就是**分治**（分而治之）。

## 三步：分、治、合

1. **分**：把大问题拆成几个**形状相同**、规模更小的子问题；
2. **治**：子问题足够小就直接解决，否则用同样的办法继续拆——这正是上一课的递归；
3. **合**：把子问题的答案合并成大问题的答案。

适用的条件是：子问题和原问题是同一类问题，而且**彼此独立**，各算各的，不重复。前面的二分查找也是分治：每次只需进入一半，另一半直接丢掉，“合”这一步什么都不用做。

## 归并排序

排序一课已经写好了合并两个有序列表的 merge，现在用递归把它补完整：

```python
def merge(left, right):
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    return result + left[i:] + right[j:]

def merge_sort(a):
    if len(a) <= 1:
        return a
    mid = len(a) // 2
    left = merge_sort(a[:mid])
    right = merge_sort(a[mid:])
    return merge(left, right)

print(merge_sort([38, 27, 43, 3, 9, 82, 10, 15]))
```

三步对应得清清楚楚：`a[:mid]` 和 `a[mid:]` 是“分”；两个递归调用是“治”，终止条件是长度不超过 1；`merge` 是“合”。打印 `[3, 9, 10, 15, 27, 38, 43, 82]`。

<svg viewBox="0 0 600 305" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<g fill="#ffffff" stroke="#3a7bd5" stroke-width="1.5">
<rect x="178" y="20" width="38" height="26"/>
<rect x="216" y="20" width="38" height="26"/>
<rect x="254" y="20" width="38" height="26"/>
<rect x="292" y="20" width="38" height="26"/>
<rect x="330" y="20" width="38" height="26"/>
<rect x="368" y="20" width="38" height="26"/>
<rect x="406" y="20" width="38" height="26"/>
<rect x="444" y="20" width="38" height="26"/>
</g>
<text x="20" y="38" fill="#3a7bd5">拆分 ↓</text>
<g fill="#ffffff" stroke="#3a7bd5" stroke-width="1.5">
<rect x="169" y="58" width="38" height="26"/>
<rect x="207" y="58" width="38" height="26"/>
<rect x="245" y="58" width="38" height="26"/>
<rect x="283" y="58" width="38" height="26"/>
<rect x="339" y="58" width="38" height="26"/>
<rect x="377" y="58" width="38" height="26"/>
<rect x="415" y="58" width="38" height="26"/>
<rect x="453" y="58" width="38" height="26"/>
</g>
<g fill="#ffffff" stroke="#3a7bd5" stroke-width="1.5">
<rect x="151" y="96" width="38" height="26"/>
<rect x="189" y="96" width="38" height="26"/>
<rect x="245" y="96" width="38" height="26"/>
<rect x="283" y="96" width="38" height="26"/>
<rect x="339" y="96" width="38" height="26"/>
<rect x="377" y="96" width="38" height="26"/>
<rect x="433" y="96" width="38" height="26"/>
<rect x="471" y="96" width="38" height="26"/>
</g>
<g fill="#ffffff" stroke="#d08a1d" stroke-width="1.5">
<rect x="115" y="134" width="38" height="26"/>
<rect x="171" y="134" width="38" height="26"/>
<rect x="227" y="134" width="38" height="26"/>
<rect x="283" y="134" width="38" height="26"/>
<rect x="339" y="134" width="38" height="26"/>
<rect x="395" y="134" width="38" height="26"/>
<rect x="451" y="134" width="38" height="26"/>
<rect x="507" y="134" width="38" height="26"/>
</g>
<g fill="#ffffff" stroke="#2f8f5b" stroke-width="1.5">
<rect x="151" y="172" width="38" height="26"/>
<rect x="189" y="172" width="38" height="26"/>
<rect x="245" y="172" width="38" height="26"/>
<rect x="283" y="172" width="38" height="26"/>
<rect x="339" y="172" width="38" height="26"/>
<rect x="377" y="172" width="38" height="26"/>
<rect x="433" y="172" width="38" height="26"/>
<rect x="471" y="172" width="38" height="26"/>
</g>
<text x="20" y="190" fill="#2f8f5b">合并 ↓</text>
<g fill="#ffffff" stroke="#2f8f5b" stroke-width="1.5">
<rect x="169" y="210" width="38" height="26"/>
<rect x="207" y="210" width="38" height="26"/>
<rect x="245" y="210" width="38" height="26"/>
<rect x="283" y="210" width="38" height="26"/>
<rect x="339" y="210" width="38" height="26"/>
<rect x="377" y="210" width="38" height="26"/>
<rect x="415" y="210" width="38" height="26"/>
<rect x="453" y="210" width="38" height="26"/>
</g>
<g fill="#ffffff" stroke="#2f8f5b" stroke-width="1.5">
<rect x="178" y="248" width="38" height="26"/>
<rect x="216" y="248" width="38" height="26"/>
<rect x="254" y="248" width="38" height="26"/>
<rect x="292" y="248" width="38" height="26"/>
<rect x="330" y="248" width="38" height="26"/>
<rect x="368" y="248" width="38" height="26"/>
<rect x="406" y="248" width="38" height="26"/>
<rect x="444" y="248" width="38" height="26"/>
</g>
<g text-anchor="middle" fill="#1d2a25"><text x="197" y="38">38</text><text x="235" y="38">27</text><text x="273" y="38">43</text><text x="311" y="38">3</text><text x="349" y="38">9</text><text x="387" y="38">82</text><text x="425" y="38">10</text><text x="463" y="38">15</text><text x="188" y="76">38</text><text x="226" y="76">27</text><text x="264" y="76">43</text><text x="302" y="76">3</text><text x="358" y="76">9</text><text x="396" y="76">82</text><text x="434" y="76">10</text><text x="472" y="76">15</text><text x="170" y="114">38</text><text x="208" y="114">27</text><text x="264" y="114">43</text><text x="302" y="114">3</text><text x="358" y="114">9</text><text x="396" y="114">82</text><text x="452" y="114">10</text><text x="490" y="114">15</text><text x="134" y="152">38</text><text x="190" y="152">27</text><text x="246" y="152">43</text><text x="302" y="152">3</text><text x="358" y="152">9</text><text x="414" y="152">82</text><text x="470" y="152">10</text><text x="526" y="152">15</text><text x="170" y="190">27</text><text x="208" y="190">38</text><text x="264" y="190">3</text><text x="302" y="190">43</text><text x="358" y="190">9</text><text x="396" y="190">82</text><text x="452" y="190">10</text><text x="490" y="190">15</text><text x="188" y="228">3</text><text x="226" y="228">27</text><text x="264" y="228">38</text><text x="302" y="228">43</text><text x="358" y="228">9</text><text x="396" y="228">10</text><text x="434" y="228">15</text><text x="472" y="228">82</text><text x="197" y="266">3</text><text x="235" y="266">9</text><text x="273" y="266">10</text><text x="311" y="266">15</text><text x="349" y="266">27</text><text x="387" y="266">38</text><text x="425" y="266">43</text><text x="463" y="266">82</text></g>
<text x="20" y="152" fill="#d08a1d">只剩 1 个</text>
<text x="300" y="298" text-anchor="middle" fill="#1d2a25">共 log2(8) = 3 层拆分、3 层合并，每层合并共处理 8 个数</text>
</svg>

**为什么是 O(n log n)？** 从上往下看：每次对半分，n 个数分到只剩 1 个，要分 log2(n) 层。每一层的所有 merge 加起来，正好把 n 个数各处理一次，是 O(n)。总共 `n × log2(n)`。100 万个数约 20 层，每层 100 万次，共约 2000 万次。对比插入排序的约 10^12 次，这就是分治的威力。

## 快速幂

计算 a 的 n 次方，最直接的是连乘 n - 1 次。分治的想法是：

- n 是偶数时，`a^n = (a^(n/2))^2`；
- n 是奇数时，`a^n = (a^(n//2))^2 × a`。

只要算出一半的结果，平方一下就行了，问题规模每次减半：

```python
def power(a, n):
    if n == 0:
        return 1
    half = power(a, n // 2)
    if n % 2 == 0:
        return half * half
    return half * half * a

print(power(2, 10), power(3, 5), power(2, 100) == 2 ** 100)
```

以 2^10 为例：2^10 = (2^5)^2，2^5 = (2^2)^2 × 2，2^2 = (2^1)^2，2^1 = (2^0)^2 × 2 = 2。往回算：2^2 = 4，2^5 = 16 × 2 = 32，2^10 = 32 × 32 = 1024。程序打印 `1024 243 True`。

递归层数约 log2(n)，每层最多 2 次乘法，所以只需约 2 × log2(n) 次乘法：n = 100 万时约 40 次，而连乘要 999999 次。注意这里 `half` 只算一次就用两遍；如果写成 `power(a, n // 2) * power(a, n // 2)`，每层分出两个调用，又回到 O(n) 了。

快速幂在密码学里天天用：加密时要计算“很大的数的很大次方再取余数”，Python 自带的 `pow(a, n, m)` 就是用这个方法算 `a^n % m` 的。

## 什么时候分治不合适

如果拆出来的子问题**大量重复**，比如上一课的斐波那契递归，fib(n - 1) 和 fib(n - 2) 里有大量相同的计算，那么分治会反复算同样的东西。这种情况要把算过的结果记下来，那是后面动态规划的内容。

## 常见错误

- 忘了终止条件，或者终止条件写成 `len(a) == 0`，长度为 1 的列表永远拆不下去（拆成空和自己）。
- 拆得不均匀：总是拆成“1 个”和“其余”，层数变成 n，效率退化成 O(n^2)。
- 合并时漏掉某一边剩下的元素。

### 自测

1. 对 16 个数做归并排序，要对半分几层？
2. 用快速幂计算 a^8，依次要先算出哪些幂？
3. 二分查找算分治吗？它的“合”是什么？

答案：1. 4 层（16 → 8 → 4 → 2 → 1）。2. 依次算出 a^1、a^2、a^4，最后平方得 a^8；从 a^1 起只需平方 3 次。3. 算；它只需解决一个子问题，不需要合并，子问题的答案就是最终答案。
""",
        "贪心": """## 收银员怎样找零

找给顾客 286 元，收银员不会去算各种组合，而是很自然地：先拿最大的 100 元，能拿几张拿几张；剩下的用 50 元，再 20 元……

```python
def make_change(amount, notes):
    result = []
    for note in notes:
        while amount >= note:
            amount -= note
            result.append(note)
    return result

r = make_change(286, [100, 50, 20, 10, 5, 1])
print(r, len(r))
```

打印 `[100, 100, 50, 20, 10, 5, 1] 7`，一共 7 张。这就是**贪心算法**：每一步都选**眼前看起来最好**的那个，选了就不再反悔。

## 贪心的特点

- **简单、快**：不用尝试所有可能，通常排个序再扫一遍就完了。
- **不回头**：一旦做出选择，以后不再改。
- 问题是：每一步都局部最好，**拼起来未必全局最好**。

## 什么时候不行

把面值换成 1、5、11，用同一个函数凑 15：

```python
def make_change(amount, notes):
    result = []
    for note in notes:
        while amount >= note:
            amount -= note
            result.append(note)
    return result

r = make_change(15, [11, 5, 1])
print(r, len(r))
```

贪心先拿 11，剩下 4 只能用 4 张 1，共 5 张：`[11, 1, 1, 1, 1] 5`。可是 5 + 5 + 5 只要 3 张！第一步拿 11 看起来最划算，却把后面的路堵死了。

人民币面值能用贪心，是因为面值之间的特殊关系（每种大面值都能被较小面值“很好地”组合出来），对任意面值并不成立。

就像爬山时总往最陡的上坡走，可能登上一个小山头就无路可走了，而真正的最高峰在另一边。贪心得到的是“局部最优”，未必是“全局最优”。

## 活动安排问题

一个会议室，有 11 个活动申请，每个有开始和结束时间（单位：时）。同一时间只能办一个，最多能安排几个？

贪心规则：**按结束时间从早到晚排序，依次检查，能接上就选**（开始时间不早于上一个选中活动的结束时间）。

<svg viewBox="0 0 600 330" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<text x="20" y="22" fill="#1d2a25">按结束时间排好序，能选就选：绿色是选中的 4 个活动</text>
<text x="40" y="50" text-anchor="middle" fill="#1d2a25">A</text>
<rect x="100" y="38" width="90" height="16" rx="3" fill="#2f8f5b" fill-opacity="0.85"/>
<text x="196" y="51" font-size="13" fill="#1d2a25">1–4</text>
<text x="40" y="72" text-anchor="middle" fill="#1d2a25">B</text>
<rect x="160" y="60" width="60" height="16" rx="3" fill="#c9c9c9" fill-opacity="0.6"/>
<text x="226" y="73" font-size="13" fill="#1d2a25">3–5</text>
<text x="40" y="94" text-anchor="middle" fill="#1d2a25">C</text>
<rect x="70" y="82" width="180" height="16" rx="3" fill="#c9c9c9" fill-opacity="0.6"/>
<text x="256" y="95" font-size="13" fill="#1d2a25">0–6</text>
<text x="40" y="116" text-anchor="middle" fill="#1d2a25">D</text>
<rect x="220" y="104" width="60" height="16" rx="3" fill="#2f8f5b" fill-opacity="0.85"/>
<text x="286" y="117" font-size="13" fill="#1d2a25">5–7</text>
<text x="40" y="138" text-anchor="middle" fill="#1d2a25">E</text>
<rect x="160" y="126" width="180" height="16" rx="3" fill="#c9c9c9" fill-opacity="0.6"/>
<text x="346" y="139" font-size="13" fill="#1d2a25">3–9</text>
<text x="40" y="160" text-anchor="middle" fill="#1d2a25">F</text>
<rect x="220" y="148" width="120" height="16" rx="3" fill="#c9c9c9" fill-opacity="0.6"/>
<text x="346" y="161" font-size="13" fill="#1d2a25">5–9</text>
<text x="40" y="182" text-anchor="middle" fill="#1d2a25">G</text>
<rect x="250" y="170" width="120" height="16" rx="3" fill="#c9c9c9" fill-opacity="0.6"/>
<text x="376" y="183" font-size="13" fill="#1d2a25">6–10</text>
<text x="40" y="204" text-anchor="middle" fill="#1d2a25">H</text>
<rect x="310" y="192" width="90" height="16" rx="3" fill="#2f8f5b" fill-opacity="0.85"/>
<text x="406" y="205" font-size="13" fill="#1d2a25">8–11</text>
<text x="40" y="226" text-anchor="middle" fill="#1d2a25">I</text>
<rect x="310" y="214" width="120" height="16" rx="3" fill="#c9c9c9" fill-opacity="0.6"/>
<text x="436" y="227" font-size="13" fill="#1d2a25">8–12</text>
<text x="40" y="248" text-anchor="middle" fill="#1d2a25">J</text>
<rect x="130" y="236" width="360" height="16" rx="3" fill="#c9c9c9" fill-opacity="0.6"/>
<text x="496" y="249" font-size="13" fill="#1d2a25">2–14</text>
<text x="40" y="270" text-anchor="middle" fill="#1d2a25">K</text>
<rect x="430" y="258" width="120" height="16" rx="3" fill="#2f8f5b" fill-opacity="0.85"/>
<text x="556" y="271" font-size="13" fill="#1d2a25">12–16</text>
<line x1="70" y1="286" x2="560" y2="286" stroke="#1d2a25" stroke-width="1.5"/>
<line x1="70" y1="286" x2="70" y2="292" stroke="#1d2a25"/>
<text x="70" y="308" text-anchor="middle" font-size="13" fill="#1d2a25">0</text>
<line x1="130" y1="286" x2="130" y2="292" stroke="#1d2a25"/>
<text x="130" y="308" text-anchor="middle" font-size="13" fill="#1d2a25">2</text>
<line x1="190" y1="286" x2="190" y2="292" stroke="#1d2a25"/>
<text x="190" y="308" text-anchor="middle" font-size="13" fill="#1d2a25">4</text>
<line x1="250" y1="286" x2="250" y2="292" stroke="#1d2a25"/>
<text x="250" y="308" text-anchor="middle" font-size="13" fill="#1d2a25">6</text>
<line x1="310" y1="286" x2="310" y2="292" stroke="#1d2a25"/>
<text x="310" y="308" text-anchor="middle" font-size="13" fill="#1d2a25">8</text>
<line x1="370" y1="286" x2="370" y2="292" stroke="#1d2a25"/>
<text x="370" y="308" text-anchor="middle" font-size="13" fill="#1d2a25">10</text>
<line x1="430" y1="286" x2="430" y2="292" stroke="#1d2a25"/>
<text x="430" y="308" text-anchor="middle" font-size="13" fill="#1d2a25">12</text>
<line x1="490" y1="286" x2="490" y2="292" stroke="#1d2a25"/>
<text x="490" y="308" text-anchor="middle" font-size="13" fill="#1d2a25">14</text>
<line x1="550" y1="286" x2="550" y2="292" stroke="#1d2a25"/>
<text x="550" y="308" text-anchor="middle" font-size="13" fill="#1d2a25">16</text>
<text x="575" y="308" text-anchor="end" font-size="13" fill="#1d2a25">时</text>
<line x1="190" y1="34" x2="190" y2="286" stroke="#2f8f5b" stroke-dasharray="3,3"/>
<line x1="280" y1="34" x2="280" y2="286" stroke="#2f8f5b" stroke-dasharray="3,3"/>
<line x1="400" y1="34" x2="400" y2="286" stroke="#2f8f5b" stroke-dasharray="3,3"/>
</svg>

```python
acts = [("A", 1, 4), ("B", 3, 5), ("C", 0, 6), ("D", 5, 7),
        ("E", 3, 9), ("F", 5, 9), ("G", 6, 10), ("H", 8, 11),
        ("I", 8, 12), ("J", 2, 14), ("K", 12, 16)]
chosen = []
end = 0
for name, s, e in sorted(acts, key=lambda a: a[2]):
    if s >= end:
        chosen.append(name)
        end = e
print(chosen)
```

每个活动是一个元组（名字, 开始, 结束），`key=lambda a: a[2]` 表示按结束时间排序。打印 `['A', 'D', 'H', 'K']`，共 4 个，这是最多的。

**为什么“最早结束”是对的？** 设想任意一个最优方案，把其中第一个活动换成“结束最早的那个”：它结束得不比原来晚，不会和后面的活动冲突，个数也不变。所以总有一个最优方案以“结束最早的活动”开头；选定它之后，剩下的又是同样的问题，一步步换下去，贪心的结果就是最优的。这种“交换论证”是证明贪心正确的常用方法。

换别的贪心规则就不行了：

- **最早开始**：先选 C（0–6），接着 G（6–10）、K（12–16），只有 3 个。
- **持续时间最短**：活动 (0, 5)、(4, 7)、(6, 11) 中最短的是 (4, 7)，选了它，另外两个都冲突，只能办 1 个；而选 (0, 5) 和 (6, 11) 能办 2 个。

## 怎样判断贪心是否可靠

1. 先用小例子找**反例**：凭直觉觉得对的贪心规则，常常几个数就能推翻。
2. 想得出交换论证，才放心使用。
3. 找到反例、或证明不了时，改用能考虑所有可能的方法，比如后面要学的动态规划。

## 常见错误

- 想当然地认为贪心一定最优，不去找反例。
- 贪心的排序依据选错了，如活动安排按开始时间或长度排序。
- 判断“能否接上”时把等号弄错：上一个 7 点结束、下一个 7 点开始，是可以接上的。

### 自测

1. 面值 100、50、20、10、5、1，用贪心法找 78 元，要几张？
2. 面值 1、7、10，凑 14，贪心法要几枚？最少几枚？
3. 活动安排问题中，贪心应该按什么排序？

答案：1. 50 + 20 + 5 + 1 + 1 + 1，共 6 张。2. 贪心 10 + 1 + 1 + 1 + 1 共 5 枚；最少是 7 + 7，2 枚。3. 按结束时间从早到晚。
""",
        "链表": """## 寻宝游戏

寻宝游戏里，每张纸条上写着一个线索和“下一张纸条藏在哪里”。拿到第一张，就能一张张找下去。**链表**就是这样存数据的：每个**节点**存一个值，外加一个指向下一个节点的**引用**（在 C 语言里叫指针）。节点可以散落在内存的任何地方，靠这根“链子”串起来。

这和列表（数组）完全不同：数组的元素在内存里一个挨一个紧密排列，所以能凭下标直接算出第 k 个元素在哪。

## 用类表示节点

```python
class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next

head = Node(3, Node(7, Node(1)))

def show(head):
    items = []
    cur = head
    while cur is not None:
        items.append(str(cur.value))
        cur = cur.next
    print(" -> ".join(items) + " -> None")

show(head)
```

`head` 指向第一个节点，最后一个节点的 next 是 `None`，表示链子到头了。遍历时用一个变量 cur 从 head 出发，一步步 `cur = cur.next`，直到 None。打印 `3 -> 7 -> 1 -> None`。

<svg viewBox="0 0 600 265" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<defs><marker id="l16" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#1d2a25"/></marker><marker id="l16r" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#d0453a"/></marker></defs>
<text x="20" y="28" fill="#1d2a25">每个节点 = 值 + 指向下一个节点的引用</text>
<text x="20" y="72" fill="#3a7bd5">head</text>
<line x1="56" y1="67" x2="86" y2="67" stroke="#3a7bd5" stroke-width="2" marker-end="url(#l16)"/>
<g fill="#ffffff" stroke="#1d2a25" stroke-width="2"><rect x="90" y="50" width="44" height="34"/><rect x="134" y="50" width="26" height="34"/><rect x="230" y="50" width="44" height="34"/><rect x="274" y="50" width="26" height="34"/><rect x="370" y="50" width="44" height="34"/><rect x="414" y="50" width="26" height="34"/></g>
<g fill="#1d2a25" text-anchor="middle" font-size="16"><text x="112" y="73">3</text><text x="252" y="73">7</text><text x="392" y="73">1</text></g>
<g fill="#1d2a25"><circle cx="147" cy="67" r="4"/><circle cx="287" cy="67" r="4"/><circle cx="427" cy="67" r="4"/></g>
<g stroke="#1d2a25" stroke-width="2" marker-end="url(#l16)"><line x1="147" y1="67" x2="226" y2="67"/><line x1="287" y1="67" x2="366" y2="67"/><line x1="427" y1="67" x2="496" y2="67"/></g>
<text x="502" y="72" fill="#1d2a25">None</text>
<text x="20" y="128" fill="#d0453a">在 3 后面插入 5：只改两个引用</text>
<g fill="#ffffff" stroke="#1d2a25" stroke-width="2"><rect x="90" y="145" width="44" height="34"/><rect x="134" y="145" width="26" height="34"/><rect x="290" y="145" width="44" height="34"/><rect x="334" y="145" width="26" height="34"/><rect x="430" y="145" width="44" height="34"/><rect x="474" y="145" width="26" height="34"/></g>
<rect x="190" y="210" width="44" height="34" fill="#fbeeec" stroke="#d0453a" stroke-width="2"/>
<rect x="234" y="210" width="26" height="34" fill="#fbeeec" stroke="#d0453a" stroke-width="2"/>
<g fill="#1d2a25" text-anchor="middle" font-size="16"><text x="112" y="168">3</text><text x="312" y="168">7</text><text x="452" y="168">1</text><text x="212" y="233">5</text></g>
<g fill="#1d2a25"><circle cx="147" cy="162" r="4"/><circle cx="347" cy="162" r="4"/><circle cx="487" cy="162" r="4"/><circle cx="247" cy="227" r="4"/></g>
<line x1="147" y1="162" x2="286" y2="162" stroke="#9a9a9a" stroke-width="2" stroke-dasharray="5,4"/>
<text x="210" y="155" text-anchor="middle" fill="#9a9a9a">原来的</text>
<g stroke="#1d2a25" stroke-width="2" marker-end="url(#l16)"><line x1="347" y1="162" x2="426" y2="162"/><line x1="487" y1="162" x2="540" y2="162"/></g>
<text x="546" y="167" fill="#1d2a25">None</text>
<g stroke="#d0453a" stroke-width="2.5" marker-end="url(#l16r)"><path d="M147,166 Q150,226 186,227" fill="none"/><path d="M247,224 Q270,190 288,176" fill="none"/></g>
<text x="290" y="240" fill="#d0453a">① 5.next = 7   ② 3.next = 5</text>
</svg>

## 插入和删除

知道了要在哪个节点后面动手，插入和删除都只需要改一两个引用，**与链表多长无关**，是 O(1)：

```python
class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next

def to_list(head):
    out = []
    while head:
        out.append(head.value)
        head = head.next
    return out

head = Node(3, Node(7, Node(1)))
head = Node(9, head)
node3 = head.next
node3.next = Node(5, node3.next)
print(to_list(head))

cur = head
while cur.next and cur.next.value != 7:
    cur = cur.next
if cur.next:
    cur.next = cur.next.next
print(to_list(head))
```

- **在头部插入**：新节点的 next 指向原来的头，再让 head 指向新节点。得 9、3、7、1。
- **在某节点后插入**：注意顺序，先让新节点指向原来的下一个，再让当前节点指向新节点；顺序反了，后半条链就丢了。得 9、3、5、7、1。
- **删除**：找到要删节点的**前一个**，让它直接跳过被删的节点：`cur.next = cur.next.next`。被跳过的节点没人再引用，Python 会自动回收它的内存。删掉 7 后得 `[9, 3, 5, 1]`。

## 反转链表

把 1 → 2 → 3 反转成 3 → 2 → 1，是链表最经典的练习。思路：沿着链子走，把每个节点的 next 改为指向它前面的节点。要用三个变量，防止链子断掉后找不到后面的节点：

```python
class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next

def reverse(head):
    prev = None
    cur = head
    while cur:
        nxt = cur.next
        cur.next = prev
        prev = cur
        cur = nxt
    return prev

head = reverse(Node("A", Node("B", Node("C"))))
while head:
    print(head.value, end=" ")
    head = head.next
```

每一轮：先用 nxt 记住下一个，再把当前节点的箭头掉头指向 prev，然后 prev、cur 都前进一步。cur 走到 None 时，prev 就是新的头。打印 `C B A`。只走一遍，O(n) 时间，O(1) 额外空间。

## 链表和数组的对比

- **按位置访问第 k 个**：数组 O(1)，直接算出地址；链表 O(n)，必须从头一个个数过去。
- **在开头插入或删除**：数组 O(n)，后面的元素全要挪；链表 O(1)。
- **在已知节点后插入或删除**：链表 O(1)；数组要挪动后面的元素。
- **内存**：数组紧凑，读起来对硬件缓存很友好；链表每个节点多存一个引用，散落各处。

所以，随机访问多就用数组（Python 的列表）；频繁在两端或中间增删、很少按位置访问时，链表更合适。前面用的 `collections.deque` 内部就是用链接起来的小块实现的，所以两头操作都很快。

链表还有变种：每个节点同时记着前一个和后一个，叫**双向链表**，可以向两个方向走，删除时也不必先找前一个节点。

## 常见错误

- 插入时先改了 `cur.next`，原来的后续节点就再也找不到了。
- 遍历时忘了 `cur = cur.next`，陷入死循环。
- 没有处理空链表（head 是 None）或只有一个节点的情况，访问 `None.next` 报 AttributeError。
- 删除头节点时忘了更新 head。

### 自测

1. 在长度为 100 万的链表中取第 50 万个元素，大约要走多少步？
2. 删除链表中某个节点时，为什么要找到它前面的那个节点？
3. 反转只有一个节点的链表，结果是什么？

答案：1. 约 50 万步，必须从头数过去。2. 要改的是前一个节点的 next，让它跳过被删的节点。3. 还是它自己；循环执行一次，prev 指向它，它的 next 为 None。
""",
        "树与二叉搜索树": """## 倒过来长的树

公司的组织结构、电脑里的文件夹、家谱，都是一层层分叉的结构，画出来像一棵倒着长的树。数据结构中的**树**就是这样：最上面一个起点，每个节点可以有几个下级，但每个节点只有一个上级。

## 树的术语

<svg viewBox="0 0 600 270" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<rect x="70" y="80" width="250" height="168" rx="12" fill="none" stroke="#3a7bd5" stroke-dasharray="6,4"/>
<text x="76" y="262" fill="#3a7bd5">以 3 为根的左子树</text>
<g stroke="#1d2a25" stroke-width="2"><line x1="300" y1="40" x2="170" y2="100"/><line x1="300" y1="40" x2="430" y2="100"/><line x1="170" y1="100" x2="100" y2="160"/><line x1="170" y1="100" x2="240" y2="160"/><line x1="430" y1="100" x2="500" y2="160"/><line x1="240" y1="160" x2="200" y2="220"/><line x1="240" y1="160" x2="280" y2="220"/><line x1="500" y1="160" x2="460" y2="220"/></g>
<g fill="#ffffff" stroke="#1d2a25" stroke-width="2"><circle cx="430" cy="100" r="18"/><circle cx="100" cy="160" r="18"/><circle cx="500" cy="160" r="18"/><circle cx="200" cy="220" r="18"/><circle cx="460" cy="220" r="18"/></g>
<g fill="#f6e3c4" stroke="#d08a1d" stroke-width="2.5"><circle cx="300" cy="40" r="18"/><circle cx="170" cy="100" r="18"/><circle cx="240" cy="160" r="18"/><circle cx="280" cy="220" r="18"/></g>
<g fill="#1d2a25" text-anchor="middle" font-size="15"><text x="300" y="45">8</text><text x="170" y="105">3</text><text x="430" y="105">10</text><text x="100" y="165">1</text><text x="240" y="165">6</text><text x="500" y="165">14</text><text x="200" y="225">4</text><text x="280" y="225">7</text><text x="460" y="225">13</text></g>
<text x="326" y="36" fill="#1d2a25">根</text>
<text x="40" y="190" fill="#1d2a25">叶子</text>
<text x="456" y="74" fill="#1d2a25">3 的父节点是 8</text>
<text x="400" y="262" fill="#d08a1d">查找 7：8 → 3 → 6 → 7</text>
<text x="540" y="104" fill="#1d2a25">第 2 层</text>
<text x="540" y="224" fill="#1d2a25">第 4 层</text>
</svg>

- **节点**：树中的每个元素；连接两个节点的线叫**边**。
- **根**：最上面的节点（图中的 8），它没有父节点。
- **父节点、子节点**：3 是 8 的子节点，8 是 3 的父节点。
- **叶子**：没有子节点的节点（1、4、7、13）。
- **子树**：某个节点和它下面的所有节点，本身也是一棵树——所以树天然适合用递归处理。
- **深度、高度**：节点在第几层；整棵树的高度是最深的层数，这棵树有 4 层。

每个节点最多有两个子节点（左孩子、右孩子）的树叫**二叉树**。

## 二叉树的三种遍历

“遍历”就是每个节点访问一次。按访问根的时机不同，分三种，都可以用递归写得很短：

```python
class TreeNode:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None

def insert(root, key):
    if root is None:
        return TreeNode(key)
    if key < root.key:
        root.left = insert(root.left, key)
    else:
        root.right = insert(root.right, key)
    return root

def preorder(t):
    return [] if t is None else [t.key] + preorder(t.left) + preorder(t.right)

def inorder(t):
    return [] if t is None else inorder(t.left) + [t.key] + inorder(t.right)

def postorder(t):
    return [] if t is None else postorder(t.left) + postorder(t.right) + [t.key]

root = None
for k in [8, 3, 10, 1, 6, 14, 4, 7, 13]:
    root = insert(root, k)
print(preorder(root))
print(inorder(root))
print(postorder(root))
```

`x if 条件 else y` 是一行写完的 if：条件成立取 x，否则取 y。对图中的树：

- **前序**（根、左、右）：8, 3, 1, 6, 4, 7, 10, 14, 13。先处理自己再处理下属，适合复制一棵树、打印目录结构。
- **中序**（左、根、右）：1, 3, 4, 6, 7, 8, 10, 13, 14。
- **后序**（左、右、根）：1, 4, 7, 6, 3, 13, 14, 10, 8。先处理完下属再处理自己，适合统计文件夹大小、删除整棵树。

## 二叉搜索树：查找和插入

上面的 `insert` 建出的是一棵**二叉搜索树**（BST）：对每个节点，**左子树的所有键都比它小，右子树的所有键都比它大**。所以中序遍历正好从小到大。

**查找**像二分查找：从根开始，比当前节点小就往左，大就往右，相等就找到，走到空位就说明不存在。

```python
class TreeNode:
    def __init__(self, key, left=None, right=None):
        self.key = key
        self.left = left
        self.right = right

def search(t, key):
    steps = 0
    while t is not None:
        steps += 1
        if key == t.key:
            return True, steps
        t = t.left if key < t.key else t.right
    return False, steps

root = TreeNode(8, TreeNode(3, TreeNode(1), TreeNode(6, TreeNode(4), TreeNode(7))),
                TreeNode(10, None, TreeNode(14, TreeNode(13))))
print(search(root, 7), search(root, 5))
```

找 7：8 → 3 → 6 → 7，4 次比较。找 5：8 → 3 → 6 → 4，4 的右边是空的，不存在。打印 `(True, 4) (False, 4)`。

**插入**也是同样地往下走，走到空位就把新节点挂上，前面的 `insert` 就是这样。比如插入 5，会挂在 4 的右边。查找和插入都只走一条从根到叶子的路，花的时间取决于**树的高度**。

## 树不平衡时会怎样

如果树长得“匀称”，n 个节点的高度约为 log2(n)，100 万个节点只有约 20 层，查找飞快。但树的形状取决于插入的顺序：按 1, 2, 3, 4, 5 的顺序插入，每个新节点都挂在上一个的右边，树退化成一条斜线——其实就是一个链表，高度是 n，查找变成 O(n)。

为了避免这种情况，实际使用的是**平衡二叉搜索树**，如 AVL 树、红黑树：每次插入、删除后自动做一些“旋转”调整，始终把高度保持在 O(log n)。许多语言的有序映射、数据库的索引都建立在这类平衡树之上。

## 常见错误

- 把二叉搜索树的规则理解成“左孩子比自己小”就够了：其实是整棵左子树都要比自己小。
- 递归遍历时忘了处理空节点（None），报 AttributeError。
- 以为二叉搜索树一定是 O(log n)：只有平衡时才是。

### 自测

1. 图中的树里，6 的子节点是哪两个？哪些是叶子？
2. 向图中的树插入 12，它会挂在哪里？
3. 对一棵二叉搜索树做中序遍历，结果有什么特点？

答案：1. 4 和 7；叶子是 1、4、7、13。2. 12 > 8 往右，12 > 10 往右，12 < 14 往左，12 < 13 往左，挂在 13 的左边。3. 从小到大排好序。
""",
        "堆": """## 急诊室的排队

医院急诊不按先来后到，而是病情最重的先看；新病人随时到来，医生每次都要找出“当前最紧急的那位”。如果每次都把所有人比较一遍，是 O(n)；如果每来一人都重新排序，又太费事。**堆**就是专门为“反复取出最大（或最小）的那个”设计的结构：取出和加入都只要 O(log n)。

## 堆是什么

堆是一棵**完全二叉树**：从上到下、从左到右一层层填满，只有最后一层可以不满，而且靠左排列。它满足**堆性质**：

- **小顶堆**：每个节点都不大于它的子节点，所以根（堆顶）就是最小值。
- **大顶堆**：每个节点都不小于它的子节点，堆顶是最大值。

注意堆只管“上下”关系，不管左右：兄弟之间谁大谁小没有规定，所以堆不是排好序的。

因为是完全二叉树，堆可以直接存放在**数组**里，不用节点和引用。下标为 i 的节点：

- 父节点下标是 `(i - 1) // 2`；
- 左孩子是 `2*i + 1`，右孩子是 `2*i + 2`。

<svg viewBox="0 0 600 300" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<g stroke="#1d2a25" stroke-width="2"><line x1="300" y1="40" x2="180" y2="95"/><line x1="300" y1="40" x2="420" y2="95"/><line x1="180" y1="95" x2="120" y2="150"/><line x1="180" y1="95" x2="240" y2="150"/><line x1="420" y1="95" x2="360" y2="150"/><line x1="420" y1="95" x2="480" y2="150"/><line x1="120" y1="150" x2="90" y2="205"/></g>
<g fill="#ffffff" stroke="#1d2a25" stroke-width="2"><circle cx="420" cy="95" r="18"/><circle cx="240" cy="150" r="18"/><circle cx="360" cy="150" r="18"/><circle cx="480" cy="150" r="18"/></g>
<g fill="#f6e3c4" stroke="#d08a1d" stroke-width="2.5"><circle cx="300" cy="40" r="18"/><circle cx="180" cy="95" r="18"/><circle cx="120" cy="150" r="18"/><circle cx="90" cy="205" r="18"/></g>
<g fill="#1d2a25" text-anchor="middle" font-size="15"><text x="300" y="45">1</text><text x="180" y="100">2</text><text x="420" y="100">3</text><text x="120" y="155">4</text><text x="240" y="155">7</text><text x="360" y="155">8</text><text x="480" y="155">10</text><text x="90" y="210">9</text></g>
<text x="330" y="36" fill="#d0453a">新加入的 1 一路上浮到堆顶</text>
<text x="130" y="210" fill="#1d2a25">先放到末尾（下标 7）</text>
<g fill="#ffffff" stroke="#1d2a25" stroke-width="1.5"><rect x="100" y="240" width="50" height="32"/><rect x="150" y="240" width="50" height="32"/><rect x="200" y="240" width="50" height="32"/><rect x="250" y="240" width="50" height="32"/><rect x="300" y="240" width="50" height="32"/><rect x="350" y="240" width="50" height="32"/><rect x="400" y="240" width="50" height="32"/><rect x="450" y="240" width="50" height="32"/></g>
<g fill="#1d2a25" text-anchor="middle"><text x="125" y="261">1</text><text x="175" y="261">2</text><text x="225" y="261">3</text><text x="275" y="261">4</text><text x="325" y="261">7</text><text x="375" y="261">8</text><text x="425" y="261">10</text><text x="475" y="261">9</text></g>
<g fill="#3a7bd5" text-anchor="middle" font-size="13"><text x="125" y="290">0</text><text x="175" y="290">1</text><text x="225" y="290">2</text><text x="275" y="290">3</text><text x="325" y="290">4</text><text x="375" y="290">5</text><text x="425" y="290">6</text><text x="475" y="290">7</text></g>
<text x="20" y="261" fill="#1d2a25">数组</text>
<text x="20" y="290" fill="#3a7bd5">下标</text>
</svg>

## 上浮和下沉

以小顶堆 [2, 4, 3, 9, 7, 8, 10] 为例。

**加入新元素：上浮。** 加入 1：先放到数组末尾（下标 7），它的父节点是下标 3 的 9。1 比 9 小，违反了堆性质，交换；再和新的父节点（下标 1 的 4）比，还是更小，交换；再和堆顶 2 比，交换。到了堆顶，停止。结果 [1, 2, 3, 4, 7, 8, 10, 9]，正是上图。

**取出堆顶：下沉。** 取走堆顶 1 后，把数组最后一个元素 9 搬到堆顶，然后让它往下沉：和两个孩子中**较小的**那个比较，比它大就交换（孩子 2 和 3，与 2 交换；孩子 4 和 7，与 4 交换），直到没有孩子比它小。结果回到 [2, 4, 3, 9, 7, 8, 10]。

上浮和下沉都只沿着一条从根到叶子的路走，而完全二叉树的高度约为 log2(n)，所以都是 **O(log n)**；查看堆顶是 O(1)。

## 用 heapq 实现优先队列

Python 自带的 `heapq` 模块把普通列表当作小顶堆来操作：

```python
import heapq

h = [2, 4, 3, 9, 7, 8, 10]
heapq.heappush(h, 1)
print(h)
print(heapq.heappop(h), h)

tasks = []
heapq.heappush(tasks, (3, "回复邮件"))
heapq.heappush(tasks, (1, "修复线上故障"))
heapq.heappush(tasks, (2, "开会"))
while tasks:
    priority, name = heapq.heappop(tasks)
    print(priority, name)
```

前两行打印的正是上面手工推出的两个数组。**优先队列**是“每次取出优先级最高的元素”的队列，用堆实现最合适。把（优先级, 任务）这样的元组放进堆，元组按第一项比较，所以数字越小越先出来：依次处理“修复线上故障”“开会”“回复邮件”。操作系统调度任务、地图导航找最短路，都离不开优先队列。

`heapq.heapify(列表)` 能把一个现成的列表原地整理成堆，只需 O(n)；`heapq.nlargest(3, 数据)` 找出最大的 3 个，比整体排序更省事。

## 堆排序

把所有元素建成堆，再一次次取出堆顶，取出的顺序就是从小到大：

```python
import heapq

def heap_sort(nums):
    h = list(nums)
    heapq.heapify(h)
    return [heapq.heappop(h) for _ in range(len(h))]

print(heap_sort([5, 3, 8, 1, 9, 2]))
```

打印 `[1, 2, 3, 5, 8, 9]`。建堆 O(n)，n 次取出各 O(log n)，总共 **O(n log n)**，而且最坏也是如此。经典的堆排序直接在原数组上用大顶堆完成，不需要额外空间。

## 常见错误

- 以为堆数组是排好序的：[1, 2, 3, 4, 7, 8, 10, 9] 中 9 就排在 10 后面。
- 想要大顶堆，但 heapq 只有小顶堆：常用的办法是存入相反数 `-x`，取出时再取反。
- 直接修改堆数组中间的元素，破坏了堆性质。

### 自测

1. 数组存放的堆中，下标 5 的节点的父节点下标是多少？左孩子呢？
2. 往小顶堆 [1, 3, 2] 中加入 0，最终数组是什么？
3. 从 100 万个数中反复取最小值，为什么用堆而不是每次排序？

答案：1. 父节点 (5 - 1) // 2 = 2；左孩子 2 × 5 + 1 = 11。2. 0 先放在下标 3，父节点是 3，交换；再和 1 交换，得 [0, 1, 2, 3]。3. 每次排序 O(n log n)，堆的取出只要 O(log n)。
""",
        "哈希表原理": """## 储物柜和号码牌

去游泳馆，管理员给你一个号码牌，你直接走到那个号码的柜子，不用一个个柜子打开找。如果能根据“名字”直接**算出**柜子的号码，就能做到一步找到——这就是**哈希表**（散列表）的思想。前面学过的 Python 字典和集合，背后都是哈希表。

## 哈希函数：把键算成位置

哈希表底层是一个数组，每个格子叫一个**桶**。**哈希函数**把任意的键变成一个整数，再对桶的个数取余数，就得到这个键应该放在哪个桶：

`位置 = hash(键) % 桶数`

举一个简单（但不太好）的哈希函数：把字符串里每个字符的编码加起来。设有 8 个桶：

```python
def h(key, size=8):
    return sum(ord(c) for c in key) % size

for k in ["cat", "dog", "bird", "act", "fish"]:
    print(k, h(k))
```

"cat" 的编码和是 99 + 97 + 116 = 312，312 % 8 = 0，放进 0 号桶。依次得到：cat 0，dog 2，bird 1，act 0，fish 2。

查找时也一样：算出 h("bird") = 1，直接去 1 号桶看，不必检查其他桶。计算哈希只与键本身的长度有关，与表里有多少数据无关。

好的哈希函数要满足：同一个键每次算出同样的结果；不同的键尽量**均匀地**分散到各个桶里；计算要快。

## 冲突怎样处理

桶的数量有限，键却可能无穷多，不同的键算出同一个位置是避免不了的，这叫**冲突**。上面 cat 和 act 都落在 0 号桶（字母相同，编码和就相同），dog 和 fish 都落在 2 号桶。两种常用的解决办法：

<svg viewBox="0 0 600 300" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<defs><marker id="h19" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#1d2a25"/></marker></defs>
<text x="20" y="24" fill="#1d2a25">拉链法：同一个桶里的键串成一条链</text>
<g fill="#ffffff" stroke="#1d2a25" stroke-width="1.5"><rect x="60" y="36" width="44" height="30"/><rect x="60" y="66" width="44" height="30"/><rect x="60" y="96" width="44" height="30"/><rect x="60" y="126" width="44" height="30"/><rect x="60" y="156" width="44" height="30"/><rect x="60" y="186" width="44" height="30"/><rect x="60" y="216" width="44" height="30"/><rect x="60" y="246" width="44" height="30"/></g>
<g fill="#3a7bd5" text-anchor="end" font-size="13"><text x="50" y="56">0</text><text x="50" y="86">1</text><text x="50" y="116">2</text><text x="50" y="146">3</text><text x="50" y="176">4</text><text x="50" y="206">5</text><text x="50" y="236">6</text><text x="50" y="266">7</text></g>
<g fill="#e9f5ee" stroke="#2f8f5b" stroke-width="1.5"><rect x="140" y="38" width="60" height="26" rx="4"/><rect x="230" y="38" width="60" height="26" rx="4"/><rect x="140" y="68" width="60" height="26" rx="4"/><rect x="140" y="98" width="60" height="26" rx="4"/><rect x="230" y="98" width="60" height="26" rx="4"/></g>
<g fill="#1d2a25" text-anchor="middle"><text x="170" y="56">cat</text><text x="260" y="56">act</text><text x="170" y="86">bird</text><text x="170" y="116">dog</text><text x="260" y="116">fish</text></g>
<g stroke="#1d2a25" stroke-width="1.5" marker-end="url(#h19)"><line x1="82" y1="51" x2="137" y2="51"/><line x1="200" y1="51" x2="227" y2="51"/><line x1="82" y1="81" x2="137" y2="81"/><line x1="82" y1="111" x2="137" y2="111"/><line x1="200" y1="111" x2="227" y2="111"/></g>
<line x1="320" y1="30" x2="320" y2="280" stroke="#1d2a25" stroke-dasharray="4,4"/>
<text x="340" y="24" fill="#1d2a25">开放寻址：被占了就往后找空位</text>
<g fill="#ffffff" stroke="#1d2a25" stroke-width="1.5"><rect x="380" y="36" width="70" height="30"/><rect x="380" y="66" width="70" height="30"/><rect x="380" y="96" width="70" height="30"/><rect x="380" y="126" width="70" height="30"/><rect x="380" y="156" width="70" height="30"/><rect x="380" y="186" width="70" height="30"/><rect x="380" y="216" width="70" height="30"/><rect x="380" y="246" width="70" height="30"/></g>
<g fill="#3a7bd5" text-anchor="end" font-size="13"><text x="370" y="56">0</text><text x="370" y="86">1</text><text x="370" y="116">2</text><text x="370" y="146">3</text><text x="370" y="176">4</text><text x="370" y="206">5</text><text x="370" y="236">6</text><text x="370" y="266">7</text></g>
<g fill="#1d2a25" text-anchor="middle"><text x="415" y="56">cat</text><text x="415" y="86">bird</text><text x="415" y="116">dog</text><text x="415" y="146" fill="#d0453a">act</text><text x="415" y="176" fill="#d0453a">fish</text></g>
<text x="470" y="136" fill="#d0453a">act 想去 0：</text>
<text x="470" y="156" fill="#d0453a">0、1、2 都满，</text>
<text x="470" y="176" fill="#d0453a">放进 3；fish</text>
<text x="470" y="196" fill="#d0453a">想去 2，放进 4</text>
</svg>

- **拉链法**：每个桶里放一个小列表（或链表），落到同一个桶的键都挂在里面。查找时先算出桶号，再在这个桶的小列表里逐个比较。
- **开放寻址**：每个桶只放一个；算出的位置被占了，就按规则往后找下一个空位（最简单的是一格格往后找，叫线性探测）。查找时也沿同样的路线找，直到找到或遇到空桶。

用拉链法写一个最简单的哈希表：

```python
class HashTable:
    def __init__(self, size=8):
        self.buckets = [[] for _ in range(size)]

    def _index(self, key):
        return hash(key) % len(self.buckets)

    def put(self, key, value):
        bucket = self.buckets[self._index(key)]
        for pair in bucket:
            if pair[0] == key:
                pair[1] = value
                return
        bucket.append([key, value])

    def get(self, key):
        for k, v in self.buckets[self._index(key)]:
            if k == key:
                return v
        raise KeyError(key)

t = HashTable()
t.put("苹果", 6.5)
t.put("香蕉", 3.0)
t.put("苹果", 7.0)
print(t.get("苹果"), t.get("香蕉"))
```

`hash()` 是 Python 自带的哈希函数，比字符编码求和好得多。同一个键再 put 会覆盖旧值。打印 `7.0 3.0`。

## 为什么查找平均只要常数时间

元素个数除以桶数叫**装载因子**。如果哈希函数分散得均匀，每个桶里平均只有“装载因子”那么多个元素。只要把装载因子控制在 1 左右或以下，每次查找只需算一次哈希、再比较一两次，与总数据量无关，所以**平均是 O(1)**。

数据越来越多时怎么办？装载因子超过某个界限（比如 2/3），就新建一个大一倍的数组，把所有元素按新的桶数重新放一遍，叫**扩容**。扩容一次要 O(n)，但因为每次翻倍，平摊到每次插入上仍是 O(1)。

最坏情况是所有键都挤进同一个桶，退化成 O(n)。好的哈希函数让这种情况几乎不会发生。

## 字典就是哈希表

Python 的 `dict` 和 `set` 都是用开放寻址的哈希表实现的。这解释了前面学到的几条规则：

- **键必须是不可修改的类型**（字符串、数字、元组）：如果键在放进去之后被修改，它的哈希值就变了，再也找不到原来的桶。所以 `{[1, 2]: "x"}` 会报 TypeError: unhashable type: 'list'。
- **`in` 查字典和集合飞快**，查列表却要逐个比较。
- 为了安全，Python 每次运行时字符串的 `hash()` 结果都不同（加入了随机数），所以不要把 hash 值保存下来下次再用。

## 常见错误

- 以为哈希表任何情况都是 O(1)：说的是平均情况，而且前提是哈希函数好。
- 用可变对象当键，或者修改了已放进集合的对象。
- 以为哈希表里的元素有顺序：早期的 Python 字典是无序的；现在的 dict 会记住插入顺序，但那是额外的设计，集合仍然没有顺序。

### 自测

1. 有 10 个桶，哈希函数是 `k % 10`，依次插入 12、22、35，用拉链法，各在哪个桶？
2. 一个哈希表有 1000 个桶，存了 1500 个元素，装载因子是多少？
3. 为什么列表不能作为字典的键？

答案：1. 12 和 22 都在 2 号桶（冲突，串成一条链），35 在 5 号桶。2. 1500 ÷ 1000 = 1.5。3. 列表可以修改，修改后哈希值会变，就找不到原来的位置了，所以 Python 不允许用它当键。
""",
        "图与遍历": """## 到处都是“图”

地铁线路图、朋友关系、网页之间的链接、城市之间的公路，都是“一些东西，以及它们之间的联系”。数学和计算机里把这种结构叫**图**（graph）。

## 顶点和边

- **顶点**（节点）：图中的“东西”，如车站、人、网页。
- **边**：两个顶点之间的联系。
- **无向图**：边没有方向，A 和 B 是朋友，B 和 A 也是。**有向图**：边有方向，A 关注了 B，B 不一定关注 A。
- **带权图**：边上有数字，如距离、时间、费用。
- 两个顶点之间有边相连，就说它们**相邻**，互为**邻居**。

树其实是一种特殊的图：连通、没有环。图比树更自由：可以有环，可以分成互不相连的几块。

<svg viewBox="0 0 600 300" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<g stroke="#1d2a25" stroke-width="2"><line x1="70" y1="140" x2="190" y2="60"/><line x1="70" y1="140" x2="190" y2="220"/><line x1="190" y1="60" x2="320" y2="140"/><line x1="190" y1="220" x2="320" y2="140"/><line x1="190" y1="220" x2="320" y2="260"/><line x1="320" y1="260" x2="440" y2="200"/><line x1="480" y1="70" x2="560" y2="70"/></g>
<g fill="#eaf1fb" stroke="#3a7bd5" stroke-width="2"><circle cx="70" cy="140" r="20"/><circle cx="190" cy="60" r="20"/><circle cx="190" cy="220" r="20"/><circle cx="320" cy="140" r="20"/><circle cx="320" cy="260" r="20"/><circle cx="440" cy="200" r="20"/></g>
<g fill="#fdf3e3" stroke="#d08a1d" stroke-width="2"><circle cx="480" cy="70" r="20"/><circle cx="560" cy="70" r="20"/></g>
<g fill="#1d2a25" text-anchor="middle" font-size="16"><text x="70" y="146">A</text><text x="190" y="66">B</text><text x="190" y="226">C</text><text x="320" y="146">D</text><text x="320" y="266">E</text><text x="440" y="206">F</text><text x="480" y="76">G</text><text x="560" y="76">H</text></g>
<g fill="#d0453a" font-size="13"><text x="40" y="112">第0层</text><text x="216" y="48">第1层</text><text x="160" y="258">第1层</text><text x="346" y="124">第2层</text><text x="268" y="290">第2层</text><text x="462" y="232">第3层</text></g>
<text x="520" y="110" text-anchor="middle" fill="#d08a1d">另一块</text>
<text x="20" y="24" fill="#1d2a25">从 A 出发的广度优先：按“离 A 几步”一层层访问</text>
</svg>

## 邻接表与邻接矩阵

程序里存图有两种常见方式。以图中 8 个顶点、7 条边的无向图为例：

**邻接表**：每个顶点记下自己的邻居列表，用字典最方便。

```python
graph = {
    "A": ["B", "C"],
    "B": ["A", "D"],
    "C": ["A", "D", "E"],
    "D": ["B", "C"],
    "E": ["C", "F"],
    "F": ["E"],
    "G": ["H"],
    "H": ["G"],
}
print(len(graph), sum(len(v) for v in graph.values()) // 2)
```

打印 `8 7`：8 个顶点；每条无向边在两端各记一次，所以邻居总数除以 2 才是边数。

**邻接矩阵**：一个 n 行 n 列的表格，第 i 行第 j 列为 1 表示 i 和 j 之间有边，否则为 0。查“两点之间有没有边”是 O(1)，但无论边多少，都要占 n^2 个格子。

现实中的图大多很“稀疏”：一个人有几百个朋友，而不是几亿个。所以通常用邻接表，占用空间与“顶点数 + 边数”成正比；顶点不多而边很密时才用矩阵。

## 广度优先遍历（BFS）

像水波一样一圈圈往外扩：先访问起点，再访问所有离它 1 步的顶点，再访问所有 2 步的……用**队列**来实现，再用一个“已访问”集合，避免在环里兜圈子、重复访问：

```python
from collections import deque

graph = {"A": ["B", "C"], "B": ["A", "D"], "C": ["A", "D", "E"],
         "D": ["B", "C"], "E": ["C", "F"], "F": ["E"], "G": ["H"], "H": ["G"]}

def bfs(start):
    seen = {start}
    queue = deque([start])
    order = []
    while queue:
        v = queue.popleft()
        order.append(v)
        for w in graph[v]:
            if w not in seen:
                seen.add(w)
                queue.append(w)
    return order

print(bfs("A"))
```

手工走一遍：队列 [A]。取出 A，邻居 B、C 入队。取出 B，邻居 A 已见过，D 入队。取出 C，A、D 已见过，E 入队。取出 D，没有新邻居。取出 E，F 入队。取出 F。顺序是 `['A', 'B', 'C', 'D', 'E', 'F']`，正是图上一层层往外的顺序。

## 深度优先遍历（DFS）

像走迷宫：沿着一条路一直走到底，走不下去了再退回上一个岔路口，换一条路。用递归（也就是调用栈）实现最自然：

```python
graph = {"A": ["B", "C"], "B": ["A", "D"], "C": ["A", "D", "E"],
         "D": ["B", "C"], "E": ["C", "F"], "F": ["E"], "G": ["H"], "H": ["G"]}

def dfs(v, seen, order):
    seen.add(v)
    order.append(v)
    for w in graph[v]:
        if w not in seen:
            dfs(w, seen, order)
    return order

print(dfs("A", set(), []))
```

手工走一遍：A → B（A 的第一个邻居）→ D（B 的新邻居）→ C（D 的新邻居）→ C 的邻居 A、D 都去过，E 没去过 → E → F。F 走到头，一层层退回，没有新的路了。顺序是 `['A', 'B', 'D', 'C', 'E', 'F']`。

两种遍历都访问每个顶点一次、每条边两次，时间是 O(顶点数 + 边数)。BFS 能找到“最少几步”，适合找最近的东西；DFS 写起来短，适合找路径、检测环、走迷宫。

## 判断连通

从 A 出发，无论 BFS 还是 DFS 都只能到达 A、B、C、D、E、F，到不了 G 和 H，所以这个图**不连通**。数一数有几块：对每个还没访问过的顶点做一次遍历，做了几次就有几块。

```python
graph = {"A": ["B", "C"], "B": ["A", "D"], "C": ["A", "D", "E"],
         "D": ["B", "C"], "E": ["C", "F"], "F": ["E"], "G": ["H"], "H": ["G"]}

def count_parts():
    seen = set()
    parts = 0
    for v in graph:
        if v not in seen:
            parts += 1
            stack = [v]
            seen.add(v)
            while stack:
                u = stack.pop()
                for w in graph[u]:
                    if w not in seen:
                        seen.add(w)
                        stack.append(w)
    return parts

print(count_parts())
```

这里用一个栈代替递归做深度优先，不怕递归太深。打印 2：{A, B, C, D, E, F} 和 {G, H}。“社交网络里两个人之间有没有联系”“断开一条线路后地铁还通不通”，都是连通性问题。

## 常见错误

- 忘了“已访问”集合：遇到环（如 A-B-D-C-A）就无限循环。
- BFS 在取出时才标记已访问：同一个顶点可能被多次放进队列。应在放入队列时就标记。
- 有向图的邻接表只记一个方向，却当成无向图来处理。

### 自测

1. 无向图有 5 个顶点、6 条边，邻接表里所有邻居列表的长度之和是多少？
2. 去掉图中的边 C-E，从 A 出发的 BFS 会访问哪些顶点？
3. 想知道从 A 到 F 最少经过几条边，用 BFS 还是 DFS？

答案：1. 12，每条边记两次。2. A、B、C、D，E 和 F 与 A 不再连通。3. BFS，它按层访问，第一次到达 F 时走的就是最少的步数（这里是 3 步）。
""",
        "最短路径": """## 导航软件在算什么

打开地图软件输入目的地，几乎立刻就能得到推荐路线。它面对的是一张巨大的图：路口是顶点，道路是边，边上的数字是距离或预计用时。“最快的路线”就是图上的**最短路径**——从起点到终点、边权之和最小的路。

## 无权图：广度优先就够了

如果每条边都一样长（比如地铁只数站数），最短路径就是“边数最少”的路。上一课的 BFS 按层访问，第一次到达某个顶点时走的步数就是最少的。只要再记下每个顶点“是从谁那里来的”，就能把路线倒推出来：

```python
from collections import deque

graph = {"A": ["B", "C"], "B": ["A", "D"], "C": ["A", "D", "E"],
         "D": ["B", "C"], "E": ["C", "F"], "F": ["E"]}

def shortest_path(start, goal):
    came_from = {start: None}
    queue = deque([start])
    while queue:
        v = queue.popleft()
        if v == goal:
            break
        for w in graph[v]:
            if w not in came_from:
                came_from[w] = v
                queue.append(w)
    if goal not in came_from:
        return None
    path = []
    while goal is not None:
        path.append(goal)
        goal = came_from[goal]
    return path[::-1]

print(shortest_path("A", "F"))
```

`came_from` 既充当“已访问”集合，又记录来路。从终点沿着来路倒推回起点，再反转，打印 `['A', 'C', 'E', 'F']`：3 步。

## 带权图：迪杰斯特拉算法

边的长度不同时，边数最少的路不一定最短。下图从 S 到 T，直接走 S-B 是 5，绕道 S-A-B 却只有 3。

<svg viewBox="0 0 600 300" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<g stroke="#c9c9c9" stroke-width="2"><line x1="50" y1="150" x2="170" y2="240"/><line x1="170" y1="60" x2="320" y2="150"/><line x1="170" y1="240" x2="450" y2="240"/><line x1="320" y1="150" x2="560" y2="150"/></g>
<g stroke="#2f8f5b" stroke-width="5"><line x1="50" y1="150" x2="170" y2="60"/><line x1="170" y1="60" x2="170" y2="240"/><line x1="170" y1="240" x2="320" y2="150"/><line x1="320" y1="150" x2="450" y2="240"/><line x1="450" y1="240" x2="560" y2="150"/></g>
<g fill="#1d2a25" font-size="15"><text x="98" y="94">2</text><text x="96" y="214">5</text><text x="178" y="155">1</text><text x="248" y="92">4</text><text x="250" y="186">1</text><text x="310" y="234">6</text><text x="394" y="186">2</text><text x="436" y="142">7</text><text x="514" y="210">3</text></g>
<g fill="#ffffff" stroke="#1d2a25" stroke-width="2"><circle cx="50" cy="150" r="20"/><circle cx="170" cy="60" r="20"/><circle cx="170" cy="240" r="20"/><circle cx="320" cy="150" r="20"/><circle cx="450" cy="240" r="20"/><circle cx="560" cy="150" r="20"/></g>
<g fill="#1d2a25" text-anchor="middle" font-size="16"><text x="50" y="156">S</text><text x="170" y="66">A</text><text x="170" y="246">B</text><text x="320" y="156">C</text><text x="450" y="246">D</text><text x="560" y="156">T</text></g>
<g fill="#d0453a" text-anchor="middle" font-size="14"><text x="50" y="190">0</text><text x="146" y="44">2</text><text x="140" y="278">3</text><text x="320" y="120">4</text><text x="480" y="278">6</text><text x="560" y="120">9</text></g>
<text x="20" y="24" fill="#1d2a25">绿色是 S 到 T 的最短路，总长 9；红字是从 S 出发的最短距离</text>
</svg>

**迪杰斯特拉（Dijkstra）算法**的步骤：

1. 起点距离设为 0，其余设为无穷大。所有顶点都“未确定”。
2. 在未确定的顶点中，取出当前距离**最小**的那个 u，把它标记为“确定”——它的最短距离不会再变了。
3. 对 u 的每个邻居 v：如果“u 的距离 + 边 u-v 的长度”比 v 现在的距离小，就更新 v 的距离（叫**松弛**），并记下 v 是从 u 来的。
4. 重复第 2、3 步，直到所有顶点都确定，或者终点被确定。

在上图上走一遍：

- 取 S（0）：A 更新为 2，B 更新为 5。
- 取 A（2）：经 A 到 B 是 2 + 1 = 3 < 5，B 更新为 3；C 更新为 2 + 4 = 6。
- 取 B（3）：经 B 到 C 是 3 + 1 = 4 < 6，C 更新为 4；D 更新为 3 + 6 = 9。
- 取 C（4）：经 C 到 D 是 4 + 2 = 6 < 9，D 更新为 6；T 更新为 4 + 7 = 11。
- 取 D（6）：经 D 到 T 是 6 + 3 = 9 < 11，T 更新为 9。
- 取 T（9），结束。最短路 S → A → B → C → D → T，长 9。

“取出距离最小的那个”正是前面学的优先队列的拿手好戏，用 heapq 实现：

```python
import heapq

edges = [("S", "A", 2), ("S", "B", 5), ("A", "B", 1), ("A", "C", 4), ("B", "C", 1),
         ("B", "D", 6), ("C", "D", 2), ("C", "T", 7), ("D", "T", 3)]
graph = {}
for a, b, w in edges:
    graph.setdefault(a, []).append((b, w))
    graph.setdefault(b, []).append((a, w))

def dijkstra(start):
    dist = {start: 0}
    done = set()
    heap = [(0, start)]
    while heap:
        d, u = heapq.heappop(heap)
        if u in done:
            continue
        done.add(u)
        for v, w in graph[u]:
            if d + w < dist.get(v, float("inf")):
                dist[v] = d + w
                heapq.heappush(heap, (d + w, v))
    return dist

print(dijkstra("S"))
```

`setdefault(键, [])` 在键不存在时先放一个空列表。`float("inf")` 表示无穷大。同一个顶点可能因多次更新被放进堆好几次，取出时如果已确定就跳过。打印各点的最短距离：S 0、A 2、B 3、C 4、D 6、T 9。用堆实现时，时间约为 O((顶点数 + 边数) × log 顶点数)。

## 地图导航中的应用

- 边权可以是距离，也可以是“按当前路况估计的用时”，于是同一对起点终点，早高峰和深夜给出的路线可能不同。
- 全国道路有上亿个路口，直接跑迪杰斯特拉太慢。实际系统会用 A* 算法（优先朝终点的方向搜索），以及提前算好的“高速公路骨架”等技巧，但核心思想仍然是迪杰斯特拉。
- 网络路由器选择数据包的转发路径、游戏角色寻路，用的也是同类算法。

## 负权边的问题

迪杰斯特拉有一个前提：**所有边权都不是负数**。它的关键一步是“当前距离最小的顶点，最短距离已经确定”，理由是再绕别的路只会更长。有了负权边，这个理由就不成立了。

例：有向边 S→A 长 2，S→B 长 3，B→A 长 -2。算法先确定 A 的距离为 2；但 S → B → A 的长度是 3 + (-2) = 1，更短，而 A 已经被“确定”，不会再改了，结果出错。

负权在现实中也有，比如某段路程能拿到补贴。有负权边时要用**贝尔曼-福特（Bellman-Ford）算法**：把所有边反复松弛（顶点数减 1）轮，慢一些，但能正确处理负权，还能发现“绕一圈总长为负”的环——那种情况下最短路根本不存在，可以无限绕下去越来越短。

## 常见错误

- 用 BFS 求带权图的最短路：它只保证边数最少。
- 顶点一旦“确定”后又去更新它；或者反过来，还没确定就提前结束。
- 只算出了最短距离，忘了记录来路，无法给出具体路线。

### 自测

1. 在上图中，如果边 B-C 的长度从 1 改成 5，S 到 C 的最短距离是多少？
2. 迪杰斯特拉算法每一步选取哪个顶点？
3. 为什么迪杰斯特拉不能处理负权边？

答案：1. 6：S → A → C = 2 + 4 = 6，比 S → A → B → C = 2 + 1 + 5 = 8 短。2. 未确定的顶点中当前距离最小的那个。3. 它假设当前最近的顶点不可能再经别的路变得更近，负权边会打破这个假设。
""",
        "动态规划": """## 别把算过的再算一遍

问你 1 + 1 + 1 + 1 + 1 等于几，你数一数说 5；再在后面加一个“+ 1”，你会立刻说 6，而不是从头再数。因为你**记住了**前面的结果。

递归一课的斐波那契递归之所以慢，就是因为同一个子问题被反复计算。**动态规划**（DP）的思路是：把大问题拆成**有重叠的**小问题，每个小问题只算一次，把结果存起来，以后直接查。它和分治的区别正在于此：分治的子问题互不重叠，动态规划的子问题大量重复。

## 两种写法：记忆化和填表

**记忆化**：保留递归的写法，但用字典记下每个算过的结果：

```python
memo = {}

def fib(n):
    if n <= 1:
        return n
    if n not in memo:
        memo[n] = fib(n - 1) + fib(n - 2)
    return memo[n]

print(fib(80))
```

每个 fib(k) 只真正计算一次，原来要算到天荒地老的 fib(80) 瞬间得出 23416728348467685。Python 自带的 `functools.lru_cache` 可以自动完成这种记忆。

**填表**：从最小的子问题开始，按顺序算到大问题，结果存在列表（表）里，连递归都不用。下面三个例子都用填表法。

## 状态和转移方程

做动态规划，关键是想清楚两件事：

- **状态**：用什么来描述一个子问题，例如 `f[i]` 表示“走到第 i 级台阶的方法数”。
- **转移方程**：大一点的状态怎样由小一点的状态算出来。

再加上**初始值**（最小的状态直接给出）和**计算顺序**（保证用到的值已经算好），就是一个完整的动态规划。

## 例一：爬楼梯

下面的例题是每次走 1 级或 2 级。如果每次可以走 1、2 或 3 级，5 级台阶有几种走法？

最后一步可能是从第 i-1、i-2 或 i-3 级上来的，所以 `f[i] = f[i-1] + f[i-2] + f[i-3]`，并约定 `f[0] = 1`（站在地面上，一种方法）。

```python
def climb(n):
    f = [0] * (n + 1)
    f[0] = 1
    for i in range(1, n + 1):
        for step in (1, 2, 3):
            if i - step >= 0:
                f[i] += f[i - step]
    return f

print(climb(5))
```

打印 `[1, 1, 2, 4, 7, 13]`：5 级台阶共 13 种走法。

## 例二：0-1 背包

背包最多装 5 千克。有三件物品：甲重 1 千克价值 6，乙重 2 千克价值 10，丙重 3 千克价值 12。每件要么拿要么不拿，怎样拿总价值最大？

先试试上一阶段的贪心法：按“每千克的价值”从高到低拿，甲 6、乙 5、丙 4，拿了甲和乙共 3 千克，丙放不下，总价值 16。但拿乙和丙正好 5 千克，价值 22。贪心又失败了。

**状态**：`dp[i][c]` 表示只考虑前 i 件物品、容量为 c 时能得到的最大价值。

**转移**：第 i 件物品（重 w、价值 v）要么不拿，价值是 `dp[i-1][c]`；要么拿（前提 w ≤ c），价值是 `dp[i-1][c-w] + v`。两者取大。

| 前 i 件 / 容量 c | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|---|
| 0 件 | 0 | 0 | 0 | 0 | 0 | 0 |
| 甲 (1, 6) | 0 | 6 | 6 | 6 | 6 | 6 |
| 乙 (2, 10) | 0 | 6 | 10 | 16 | 16 | 16 |
| 丙 (3, 12) | 0 | 6 | 10 | 16 | 18 | 22 |

例如右下角：不拿丙是 16；拿丙，剩余容量 2，查上一行得 10，10 + 12 = 22。取 22。

```python
def knapsack(items, cap):
    dp = [[0] * (cap + 1) for _ in range(len(items) + 1)]
    for i, (w, v) in enumerate(items, 1):
        for c in range(cap + 1):
            dp[i][c] = dp[i - 1][c]
            if w <= c:
                dp[i][c] = max(dp[i][c], dp[i - 1][c - w] + v)
    return dp[-1][-1]

print(knapsack([(1, 6), (2, 10), (3, 12)], 5))
```

打印 22。表格有 (物品数 + 1) × (容量 + 1) 格，每格 O(1)，时间是 O(物品数 × 容量)。

## 例三：最长公共子序列

**子序列**是从字符串中删掉一些字符（也可以不删）、剩下的按原顺序排列，不要求连续。比如 BCBA 是 ABCBDAB 的子序列。两个字符串都有的最长子序列，叫**最长公共子序列**（LCS），可用来比较两份文件的差异、比较两段 DNA。

**状态**：`dp[i][j]` 是 X 的前 i 个字符和 Y 的前 j 个字符的 LCS 长度。

**转移**：如果 X 的第 i 个字符等于 Y 的第 j 个字符，`dp[i][j] = dp[i-1][j-1] + 1`；否则 `dp[i][j] = max(dp[i-1][j], dp[i][j-1])`，即扔掉其中一个字符串的最后一个字符，取较好的那个。

<svg viewBox="0 0 600 310" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<text x="20" y="22" fill="#1d2a25">dp[i][j]：X 的前 i 个字符与 Y 的前 j 个字符的最长公共子序列长度</text>
<g stroke="#1d2a25" stroke-width="1"><rect x="90" y="56" width="40" height="28" fill="#ffffff"/><rect x="130" y="56" width="40" height="28" fill="#ffffff"/><rect x="170" y="56" width="40" height="28" fill="#ffffff"/><rect x="210" y="56" width="40" height="28" fill="#ffffff"/><rect x="250" y="56" width="40" height="28" fill="#ffffff"/><rect x="290" y="56" width="40" height="28" fill="#ffffff"/><rect x="330" y="56" width="40" height="28" fill="#ffffff"/><rect x="90" y="84" width="40" height="28" fill="#ffffff"/><rect x="130" y="84" width="40" height="28" fill="#ffffff"/><rect x="170" y="84" width="40" height="28" fill="#ffffff"/><rect x="210" y="84" width="40" height="28" fill="#ffffff"/><rect x="250" y="84" width="40" height="28" fill="#ffffff"/><rect x="290" y="84" width="40" height="28" fill="#ffffff"/><rect x="330" y="84" width="40" height="28" fill="#ffffff"/><rect x="90" y="112" width="40" height="28" fill="#ffffff"/><rect x="130" y="112" width="40" height="28" fill="#cfe8d8"/><rect x="170" y="112" width="40" height="28" fill="#f6e3c4"/><rect x="210" y="112" width="40" height="28" fill="#ffffff"/><rect x="250" y="112" width="40" height="28" fill="#ffffff"/><rect x="290" y="112" width="40" height="28" fill="#ffffff"/><rect x="330" y="112" width="40" height="28" fill="#ffffff"/><rect x="90" y="140" width="40" height="28" fill="#ffffff"/><rect x="130" y="140" width="40" height="28" fill="#ffffff"/><rect x="170" y="140" width="40" height="28" fill="#ffffff"/><rect x="210" y="140" width="40" height="28" fill="#cfe8d8"/><rect x="250" y="140" width="40" height="28" fill="#f6e3c4"/><rect x="290" y="140" width="40" height="28" fill="#ffffff"/><rect x="330" y="140" width="40" height="28" fill="#ffffff"/><rect x="90" y="168" width="40" height="28" fill="#ffffff"/><rect x="130" y="168" width="40" height="28" fill="#ffffff"/><rect x="170" y="168" width="40" height="28" fill="#ffffff"/><rect x="210" y="168" width="40" height="28" fill="#ffffff"/><rect x="250" y="168" width="40" height="28" fill="#ffffff"/><rect x="290" y="168" width="40" height="28" fill="#cfe8d8"/><rect x="330" y="168" width="40" height="28" fill="#ffffff"/><rect x="90" y="196" width="40" height="28" fill="#ffffff"/><rect x="130" y="196" width="40" height="28" fill="#ffffff"/><rect x="170" y="196" width="40" height="28" fill="#ffffff"/><rect x="210" y="196" width="40" height="28" fill="#ffffff"/><rect x="250" y="196" width="40" height="28" fill="#ffffff"/><rect x="290" y="196" width="40" height="28" fill="#f6e3c4"/><rect x="330" y="196" width="40" height="28" fill="#ffffff"/><rect x="90" y="224" width="40" height="28" fill="#ffffff"/><rect x="130" y="224" width="40" height="28" fill="#ffffff"/><rect x="170" y="224" width="40" height="28" fill="#ffffff"/><rect x="210" y="224" width="40" height="28" fill="#ffffff"/><rect x="250" y="224" width="40" height="28" fill="#ffffff"/><rect x="290" y="224" width="40" height="28" fill="#ffffff"/><rect x="330" y="224" width="40" height="28" fill="#cfe8d8"/><rect x="90" y="252" width="40" height="28" fill="#ffffff"/><rect x="130" y="252" width="40" height="28" fill="#ffffff"/><rect x="170" y="252" width="40" height="28" fill="#ffffff"/><rect x="210" y="252" width="40" height="28" fill="#ffffff"/><rect x="250" y="252" width="40" height="28" fill="#ffffff"/><rect x="290" y="252" width="40" height="28" fill="#ffffff"/><rect x="330" y="252" width="40" height="28" fill="#f6e3c4"/></g>
<g text-anchor="middle" fill="#1d2a25"><text x="110" y="75">0</text><text x="150" y="75">0</text><text x="190" y="75">0</text><text x="230" y="75">0</text><text x="270" y="75">0</text><text x="310" y="75">0</text><text x="350" y="75">0</text><text x="110" y="103">0</text><text x="150" y="103">0</text><text x="190" y="103">0</text><text x="230" y="103">0</text><text x="270" y="103">1</text><text x="310" y="103">1</text><text x="350" y="103">1</text><text x="110" y="131">0</text><text x="150" y="131">1</text><text x="190" y="131">1</text><text x="230" y="131">1</text><text x="270" y="131">1</text><text x="310" y="131">2</text><text x="350" y="131">2</text><text x="110" y="159">0</text><text x="150" y="159">1</text><text x="190" y="159">1</text><text x="230" y="159">2</text><text x="270" y="159">2</text><text x="310" y="159">2</text><text x="350" y="159">2</text><text x="110" y="187">0</text><text x="150" y="187">1</text><text x="190" y="187">1</text><text x="230" y="187">2</text><text x="270" y="187">2</text><text x="310" y="187">3</text><text x="350" y="187">3</text><text x="110" y="215">0</text><text x="150" y="215">1</text><text x="190" y="215">2</text><text x="230" y="215">2</text><text x="270" y="215">2</text><text x="310" y="215">3</text><text x="350" y="215">3</text><text x="110" y="243">0</text><text x="150" y="243">1</text><text x="190" y="243">2</text><text x="230" y="243">2</text><text x="270" y="243">3</text><text x="310" y="243">3</text><text x="350" y="243">4</text><text x="110" y="271">0</text><text x="150" y="271">1</text><text x="190" y="271">2</text><text x="230" y="271">2</text><text x="270" y="271">3</text><text x="310" y="271">4</text><text x="350" y="271">4</text></g>
<g text-anchor="middle" fill="#3a7bd5" font-size="15"><text x="150" y="48">B</text><text x="190" y="48">D</text><text x="230" y="48">C</text><text x="270" y="48">A</text><text x="310" y="48">B</text><text x="350" y="48">A</text><text x="74" y="103">A</text><text x="74" y="131">B</text><text x="74" y="159">C</text><text x="74" y="187">B</text><text x="74" y="215">D</text><text x="74" y="243">A</text><text x="74" y="271">B</text></g>
<text x="60" y="48" fill="#3a7bd5">X/Y</text>
<text x="390" y="80" fill="#2f8f5b">绿色格：两字母相同，</text>
<text x="390" y="104" fill="#2f8f5b">来自左上角 + 1</text>
<text x="390" y="128" fill="#d08a1d">橙色格：沿较大的</text>
<text x="390" y="152" fill="#d08a1d">一边往回走</text>
<text x="390" y="176" fill="#1d2a25">从右下角倒推，</text>
<text x="390" y="200" fill="#1d2a25">读出绿色格的字母：</text>
<text x="390" y="224" fill="#2f8f5b">B C B A，长度 4</text>
</svg>

```python
def lcs(x, y):
    dp = [[0] * (len(y) + 1) for _ in range(len(x) + 1)]
    for i in range(1, len(x) + 1):
        for j in range(1, len(y) + 1):
            if x[i - 1] == y[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])
    return dp[-1][-1]

print(lcs("ABCBDAB", "BDCABA"), lcs("动态规划", "规划动态"))
```

打印 `4 2`。时间 O(m × n)。

## 常见错误

- 状态定义不清，说不出 `dp[i]` 到底代表什么。先用一句话写下定义，再写转移方程。
- 忘了初始值，或计算顺序不对，用到了还没算的格子。
- 下标差一：表格比字符串多一行一列（第 0 行、第 0 列代表空串），访问字符时要用 `i - 1`。

### 自测

1. 每次走 1 或 2 级，6 级台阶有几种走法？
2. 背包例子中，容量改为 4，最大价值是多少？
3. "ABC" 和 "AC" 的最长公共子序列长度是几？

答案：1. 13（1、2、3、5、8、13）。2. 18，拿甲和丙（表中 dp[3][4]）。3. 2，即 "AC"。
""",
        "回溯": """## 走迷宫的笨办法，也是最可靠的办法

走迷宫时，到了岔路口就选一条走；走进死胡同，就**退回**最近的岔路口，换一条没走过的路。只要坚持这样做，迟早能找到出口，或者确定没有出口。这就是**回溯**：一步步做选择，走不通就撤销最后一个选择，换别的试。

回溯适合“要从很多种组合里找出所有（或一个）符合要求的”问题：排列、组合、填数独、排座位……

## 回溯的套路

```text
def 回溯(已做的选择):
    if 选择已经完整:
        记录答案
        return
    for 每个可选项:
        if 这个选项不行:
            continue          # 剪枝
        做出选择
        回溯(已做的选择)
        撤销选择              # 恢复原样，再试下一个
```

“做选择—递归—撤销”是核心。撤销这一步保证试完一个分支后，状态回到和试之前一模一样，下一个选项才能在干净的状态上尝试。

## 例一：全排列

1、2、3 有多少种排法？用回溯列出来：

```python
def permutations(nums):
    result = []
    path = []
    used = [False] * len(nums)

    def backtrack():
        if len(path) == len(nums):
            result.append(path[:])
            return
        for i in range(len(nums)):
            if used[i]:
                continue
            used[i] = True
            path.append(nums[i])
            backtrack()
            path.pop()
            used[i] = False

    backtrack()
    return result

print(permutations([1, 2, 3]))
```

`path` 是当前已经排好的部分，`used` 记录哪些数已经用过。`result.append(path[:])` 要存一份**拷贝**：path 之后还会被修改。函数里面还可以再定义函数，内层的 backtrack 能直接使用外层的变量。打印 6 种：`[[1, 2, 3], [1, 3, 2], [2, 1, 3], [2, 3, 1], [3, 1, 2], [3, 2, 1]]`。

<svg viewBox="0 0 600 290" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<defs><marker id="b26" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#d0453a"/></marker></defs>
<g stroke="#1d2a25" stroke-width="1.5"><line x1="300" y1="40" x2="100" y2="110"/><line x1="300" y1="40" x2="300" y2="110"/><line x1="300" y1="40" x2="500" y2="110"/><line x1="100" y1="110" x2="50" y2="180"/><line x1="100" y1="110" x2="150" y2="180"/><line x1="300" y1="110" x2="250" y2="180"/><line x1="300" y1="110" x2="350" y2="180"/><line x1="500" y1="110" x2="450" y2="180"/><line x1="500" y1="110" x2="550" y2="180"/><line x1="50" y1="180" x2="50" y2="240"/><line x1="150" y1="180" x2="150" y2="240"/><line x1="250" y1="180" x2="250" y2="240"/><line x1="350" y1="180" x2="350" y2="240"/><line x1="450" y1="180" x2="450" y2="240"/><line x1="550" y1="180" x2="550" y2="240"/></g>
<g fill="#ffffff" stroke="#1d2a25" stroke-width="1.5"><rect x="275" y="28" width="50" height="24" rx="12"/><rect x="75" y="98" width="50" height="24" rx="12"/><rect x="275" y="98" width="50" height="24" rx="12"/><rect x="475" y="98" width="50" height="24" rx="12"/><rect x="25" y="168" width="50" height="24" rx="12"/><rect x="125" y="168" width="50" height="24" rx="12"/><rect x="225" y="168" width="50" height="24" rx="12"/><rect x="325" y="168" width="50" height="24" rx="12"/><rect x="425" y="168" width="50" height="24" rx="12"/><rect x="525" y="168" width="50" height="24" rx="12"/></g>
<g fill="#e9f5ee" stroke="#2f8f5b" stroke-width="2"><rect x="20" y="228" width="60" height="26" rx="5"/><rect x="120" y="228" width="60" height="26" rx="5"/><rect x="220" y="228" width="60" height="26" rx="5"/><rect x="320" y="228" width="60" height="26" rx="5"/><rect x="420" y="228" width="60" height="26" rx="5"/><rect x="520" y="228" width="60" height="26" rx="5"/></g>
<g fill="#1d2a25" text-anchor="middle"><text x="300" y="45">[ ]</text><text x="100" y="115">1</text><text x="300" y="115">2</text><text x="500" y="115">3</text><text x="50" y="185">1 2</text><text x="150" y="185">1 3</text><text x="250" y="185">2 1</text><text x="350" y="185">2 3</text><text x="450" y="185">3 1</text><text x="550" y="185">3 2</text><text x="50" y="246">1 2 3</text><text x="150" y="246">1 3 2</text><text x="250" y="246">2 1 3</text><text x="350" y="246">2 3 1</text><text x="450" y="246">3 1 2</text><text x="550" y="246">3 2 1</text></g>
<path d="M80,236 Q100,215 92,124" fill="none" stroke="#d0453a" stroke-width="1.8" stroke-dasharray="4,3" marker-end="url(#b26)"/>
<text x="20" y="282" fill="#d0453a">虚线：得到 1 2 3 后撤销 3、撤销 2，回到“1”，改选 3，得到 1 3 2</text>
<text x="340" y="45" fill="#1d2a25">每一层选一个还没用过的数</text>
</svg>

整个搜索过程是一棵树：每一层做一次选择，叶子就是完整的答案。回溯就是**深度优先**地走遍这棵树。n 个数有 n! 种排列，10 个数就有 3628800 种，所以回溯通常只用于规模不大的问题。

## 例二：八皇后

在 8×8 的国际象棋棋盘上放 8 个皇后，使它们互不攻击：任意两个不在同一行、同一列、同一条斜线上。下面的例题用 4×4 的棋盘手工走了一遍，这里用程序解 8×8：

```python
def queens(n):
    solutions = []
    cols = []

    def safe(row, col):
        for r, c in enumerate(cols):
            if c == col or abs(c - col) == row - r:
                return False
        return True

    def place(row):
        if row == n:
            solutions.append(cols[:])
            return
        for col in range(n):
            if safe(row, col):
                cols.append(col)
                place(row + 1)
                cols.pop()

    place(0)
    return solutions

s = queens(8)
print(len(s), s[0])
```

每一行放一个皇后，所以“同一行”的冲突自动避免了；`cols[r]` 记录第 r 行的皇后在第几列。两个皇后在同一条斜线上，当且仅当它们的行差等于列差的绝对值。打印 `92 [0, 4, 7, 5, 2, 6, 1, 3]`：共 92 种放法，第一种是各行依次放在第 0、4、7、5、2、6、1、3 列。

## 剪枝：减少无用的尝试

如果不加判断，把 8 个皇后在每行的 8 个位置随便放完再检查，要检查 8^8 = 16777216 种摆法。上面的程序每放一个就用 `safe` 检查，一旦冲突**立即放弃这一整枝**，不再往下放。统计一下，place 只被调用了 2057 次。

这种“提前发现走不通，就剪掉整个分支”的做法叫**剪枝**。剪得越早，省得越多：

- **可行性剪枝**：当前选择已经违反规则（如皇后冲突、数独同一行有重复的数）。
- **最优性剪枝**：求最优解时，如果当前这条路无论怎么走都不可能比已找到的最好答案更好，就不必走下去。

回溯的效率几乎全靠剪枝。好的剪枝能把指数级的搜索压缩到可以接受的程度。

## 常见错误

- 忘了撤销选择（`path.pop()`、`used[i] = False`），后面的尝试都在“脏”状态上进行，结果错乱。
- 记录答案时直接 `result.append(path)` 而不是拷贝，最后所有答案都变成同一个（空）列表。
- 检查放得太晚：等全部放完才检查，失去了剪枝的意义。

### 自测

1. 1、2、3、4 共有多少种排列？
2. 回溯中“撤销选择”这一步起什么作用？
3. 第 0 行的皇后在第 2 列，第 3 行第 5 列的位置能放吗？

答案：1. 4! = 24 种。2. 把状态恢复到做选择之前，让下一个选项在同样的状态下尝试。3. 不能：行差 3，列差 |5 - 2| = 3，在同一条斜线上。
""",
        "字符串算法": """## 在文章里找一个词

按 Ctrl+F 在一篇文章里找一个词，搜索引擎在几十亿个网页里找关键词，生物学家在长达几十亿个碱基的 DNA 里找一段特定的序列……这些都是**字符串匹配**：在长文本 T（长度 n）中找模式 P（长度 m）出现的位置。

## 朴素匹配为什么慢

最直接的方法：把 P 对齐到 T 的每一个位置，从头逐个字符比较，全部相同就找到；有一个不同，就把 P 右移一位，**从头再比**。

```python
def naive_search(text, pattern):
    n, m = len(text), len(pattern)
    found, compares = [], 0
    for s in range(n - m + 1):
        k = 0
        while k < m:
            compares += 1
            if text[s + k] != pattern[k]:
                break
            k += 1
        if k == m:
            found.append(s)
    return found, compares

print(naive_search("ABABABABC", "ABABC"))
```

打印 `([4], 17)`：在位置 4 找到，共比较 17 次。问题在于：每次失配后，文本里已经比对过的字符又被重新比了一遍。最坏情况下（比如在一长串 A 里找 AAAB）要比较约 n × m 次，是 O(n × m)。

## KMP 算法的思路

KMP 算法（以三位发明者的姓氏首字母命名）的关键观察是：**失配时，已经匹配上的那一段我们是知道的**，可以利用它直接跳到下一个可能成功的位置，文本里的指针永不后退。

<svg viewBox="0 0 600 290" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<g fill="#1d2a25" font-size="14"><text x="20" y="49">文本 T</text><text x="20" y="99">第一次</text><text x="20" y="159">朴素</text><text x="20" y="219">KMP</text></g>
<g fill="#ffffff" stroke="#1d2a25"><rect x="110" y="30" width="36" height="28"/><rect x="146" y="30" width="36" height="28"/><rect x="182" y="30" width="36" height="28"/><rect x="218" y="30" width="36" height="28"/><rect x="254" y="30" width="36" height="28"/><rect x="290" y="30" width="36" height="28"/><rect x="326" y="30" width="36" height="28"/><rect x="362" y="30" width="36" height="28"/><rect x="398" y="30" width="36" height="28"/></g>
<g fill="#1d2a25" text-anchor="middle"><text x="128" y="49">A</text><text x="164" y="49">B</text><text x="200" y="49">A</text><text x="236" y="49">B</text><text x="272" y="49">A</text><text x="308" y="49">B</text><text x="344" y="49">A</text><text x="380" y="49">B</text><text x="416" y="49">C</text></g>
<g stroke="#1d2a25"><rect x="110" y="80" width="36" height="28" fill="#cfe8d8"/><rect x="146" y="80" width="36" height="28" fill="#cfe8d8"/><rect x="182" y="80" width="36" height="28" fill="#cfe8d8"/><rect x="218" y="80" width="36" height="28" fill="#cfe8d8"/><rect x="254" y="80" width="36" height="28" fill="#f5cfcb"/></g>
<g fill="#1d2a25" text-anchor="middle"><text x="128" y="99">A</text><text x="164" y="99">B</text><text x="200" y="99">A</text><text x="236" y="99">B</text><text x="272" y="99">C</text></g>
<text x="300" y="99" fill="#d0453a">C ≠ A，失配；已知前 4 个 ABAB 对上了</text>
<g stroke="#1d2a25" fill="#ffffff"><rect x="146" y="140" width="36" height="28"/><rect x="182" y="140" width="36" height="28"/><rect x="218" y="140" width="36" height="28"/><rect x="254" y="140" width="36" height="28"/><rect x="290" y="140" width="36" height="28"/></g>
<g fill="#1d2a25" text-anchor="middle"><text x="164" y="159">A</text><text x="200" y="159">B</text><text x="236" y="159">A</text><text x="272" y="159">B</text><text x="308" y="159">C</text></g>
<text x="340" y="159" fill="#1d2a25">右移 1 位，从头再比</text>
<g stroke="#1d2a25"><rect x="182" y="200" width="36" height="28" fill="#e8e8e8"/><rect x="218" y="200" width="36" height="28" fill="#e8e8e8"/><rect x="254" y="200" width="36" height="28" fill="#ffffff" stroke-width="2.5"/><rect x="290" y="200" width="36" height="28" fill="#ffffff"/><rect x="326" y="200" width="36" height="28" fill="#ffffff"/></g>
<g fill="#1d2a25" text-anchor="middle"><text x="200" y="219">A</text><text x="236" y="219">B</text><text x="272" y="219">A</text><text x="308" y="219">B</text><text x="344" y="219">C</text></g>
<text x="376" y="219" fill="#2f8f5b">右移 2 位，开头的 AB</text>
<text x="376" y="239" fill="#2f8f5b">已知对上，不用再比</text>
<text x="20" y="276" fill="#1d2a25">ABAB 的结尾 AB 正好等于它的开头 AB（部分匹配表中 ABAB 对应 2）</text>
</svg>

上图中，模式 ABABC 的前 4 个字符 ABAB 已和文本对上，第 5 个失配。ABAB 的**结尾两个字符 AB 恰好等于它的开头两个字符 AB**，所以把模式右移 2 位，让开头的 AB 对准刚才结尾的 AB，接着从模式的第 3 个字符比起，文本指针不动。

为此，KMP 事先为模式算出一张**部分匹配表**：对模式的每个前缀，记下“既是它的开头、又是它的结尾的最长子串”的长度（不算整个前缀本身）。ABABC 的表是 `[0, 0, 1, 2, 0]`。这张表只与模式有关，算一次 O(m)；匹配时文本只扫一遍，O(n)。总共 **O(n + m)**。

```python
def build_table(p):
    table = [0] * len(p)
    k = 0
    for i in range(1, len(p)):
        while k > 0 and p[i] != p[k]:
            k = table[k - 1]
        if p[i] == p[k]:
            k += 1
        table[i] = k
    return table

def kmp_search(text, p):
    table, k, found = build_table(p), 0, []
    for i, ch in enumerate(text):
        while k > 0 and ch != p[k]:
            k = table[k - 1]
        if ch == p[k]:
            k += 1
        if k == len(p):
            found.append(i - len(p) + 1)
            k = table[k - 1]
    return found

print(build_table("ABABC"), kmp_search("ABABABABC", "ABABC"))
```

k 表示“模式已经匹配了几个字符”。失配时 k 按表回退，而不是归零。打印 `[0, 0, 1, 2, 0] [4]`。KMP 的代码短小但很精巧，不必一下子全部吃透，先记住“利用已匹配的部分、文本不回头”这个思想。

## 字典树

输入法、搜索框的**自动补全**：你打出“ca”，它立刻列出 car、cat、cart。如果把所有词放在列表里逐个检查开头，词库很大时就慢了。**字典树**（Trie，前缀树）把有共同前缀的词合并存放：从根出发，每条边代表一个字符，从根到某个节点的路径就是一个前缀。

```python
def build_trie(words):
    root = {}
    for w in words:
        node = root
        for ch in w:
            node = node.setdefault(ch, {})
        node["$"] = True
    return root

def starts_with(root, prefix):
    node = root
    for ch in prefix:
        if ch not in node:
            return []
        node = node[ch]
    result = []
    def collect(n, path):
        if "$" in n:
            result.append(prefix + path)
        for ch, child in n.items():
            if ch != "$":
                collect(child, path + ch)
    collect(node, "")
    return result

trie = build_trie(["car", "cat", "cart", "dog", "do"])
print(starts_with(trie, "ca"), starts_with(trie, "do"), starts_with(trie, "x"))
```

每个节点是一个字典，键是下一个字符；`"$"` 标记“这里是一个完整的词”。查找一个前缀只需走前缀长度那么多步，**与词库大小无关**。打印 `['car', 'cart', 'cat'] ['do', 'dog'] []`。

## 正则表达式的基本用法

很多时候要找的不是一个固定的词，而是一种“模式”：所有数字、所有日期、所有邮箱地址。**正则表达式**就是描述这种模式的小语言，Python 用 `re` 模块：

- `\\d` 一个数字，`\\w` 一个字母、数字或下划线，`\\s` 一个空白字符，`.` 任意一个字符；
- `[abc]` 其中任意一个，`[0-9]` 一个数字，`[^0-9]` 不是数字的字符；
- `*` 前面的出现 0 次或更多，`+` 1 次或更多，`?` 0 或 1 次，`{4}` 正好 4 次；
- `^` 开头，`$` 结尾，`( )` 分组，把匹配到的部分单独取出来。

```python
import re

print(re.findall(r"\\d+", "苹果 3 斤 12 元，香蕉 25 元"))
print(re.findall(r"(\\d{4})-(\\d{2})-(\\d{2})", "开学 2025-09-01，放假 2026-01-20"))
print(re.sub(r"\\s+", " ", "多余   的    空格"))
print(bool(re.fullmatch(r"[A-Za-z_]\\w*", "user_1")), bool(re.fullmatch(r"[A-Za-z_]\\w*", "1user")))
```

字符串前加 `r` 表示原样字符串，反斜杠不做特殊处理，写正则时总是加上。依次打印：`['3', '12', '25']`；`[('2025', '09', '01'), ('2026', '01', '20')]`；“多余 的 空格”；`True False`（合法的变量名不能以数字开头）。`findall` 找出所有匹配，`sub` 替换，`fullmatch` 检查整个字符串是否符合模式，`search` 找第一个匹配。

## 常见错误

- 正则不加 `r`，反斜杠被 Python 先处理掉了。
- `.` 匹配任意字符，想匹配真正的点号要写 `\\.`。
- `+`、`*` 默认尽量多匹配（贪婪），`<.+>` 会从第一个 `<` 一直匹配到最后一个 `>`；要尽量少匹配写 `<.+?>`。
- 用正则解析复杂的嵌套结构（如完整的 HTML），往往越写越乱，应改用专门的解析库。

### 自测

1. 模式 AAAA 的部分匹配表是什么？
2. 字典树中查找前缀“ca”需要走几步？
3. 写一个正则，匹配 11 位、以 1 开头的数字串。

答案：1. `[0, 1, 2, 3]`。2. 2 步，与词库大小无关。3. `^1\\d{10}$`，或用 `re.fullmatch(r"1\\d{10}", s)`。
""",
        "并查集": """## 谁和谁是一伙的

一个班里，“小明和小红是朋友”“小红和小刚是朋友”……朋友的朋友也算一个圈子。老师不断收到这样的消息，还要随时回答：“小明和小丽在同一个圈子吗？”

这类问题有两个操作：

- **合并**（union）：把两个元素所在的组合并成一组；
- **查询**（find）：找出一个元素属于哪一组，从而判断两个元素是否同组。

**并查集**（Union-Find）是专门做这两件事的结构，两种操作几乎都是常数时间。

## 每组选一个代表

办法是：每组选一个**代表**（根），组里每个元素都记着自己的“上级”，顺着上级一路往上走，最终到达代表。代表的上级是它自己。用一个列表 `parent` 就能存下所有的上级关系，整个结构是一片“树林”，每棵树是一组。

- **find(x)**：从 x 出发顺着 parent 往上走，直到 `parent[r] == r`，r 就是代表。
- **union(a, b)**：分别找到 a 和 b 的代表，如果不同，就让其中一个代表的上级指向另一个。
- 两个元素同组，当且仅当它们的代表相同。

## 路径压缩

如果合并时运气不好，树可能长成一条长链，find 要走很多步。**路径压缩**：在 find 的过程中，把一路经过的每个元素都直接挂到代表下面。下次再查它们，一步就到。

<svg viewBox="0 0 600 250" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<defs><marker id="u29" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#1d2a25"/></marker></defs>
<text x="150" y="24" text-anchor="middle" fill="#1d2a25">find(1) 之前：要走 3 步</text>
<text x="450" y="24" text-anchor="middle" fill="#1d2a25">find(1) 之后：路上的都直接挂到 4</text>
<line x1="300" y1="36" x2="300" y2="240" stroke="#1d2a25" stroke-dasharray="4,4"/>
<g stroke="#1d2a25" stroke-width="2" marker-end="url(#u29)"><line x1="150" y1="212" x2="150" y2="172"/><line x1="150" y1="148" x2="150" y2="108"/><line x1="150" y1="84" x2="150" y2="68"/><line x1="230" y1="148" x2="166" y2="62"/></g>
<g fill="#ffffff" stroke="#1d2a25" stroke-width="2"><circle cx="150" cy="224" r="14"/><circle cx="150" cy="160" r="14"/><circle cx="150" cy="96" r="14"/><circle cx="230" cy="160" r="14"/></g>
<circle cx="150" cy="54" r="15" fill="#f6e3c4" stroke="#d08a1d" stroke-width="2.5"/>
<g fill="#1d2a25" text-anchor="middle"><text x="150" y="229">1</text><text x="150" y="165">2</text><text x="150" y="101">3</text><text x="150" y="59">4</text><text x="230" y="165">5</text></g>
<text x="174" y="58" fill="#d08a1d">代表</text>
<g stroke="#2f8f5b" stroke-width="2" marker-end="url(#u29)"><line x1="370" y1="148" x2="440" y2="66"/><line x1="430" y1="148" x2="446" y2="70"/><line x1="490" y1="148" x2="456" y2="70"/><line x1="550" y1="148" x2="462" y2="64"/></g>
<g fill="#ffffff" stroke="#1d2a25" stroke-width="2"><circle cx="370" cy="160" r="14"/><circle cx="430" cy="160" r="14"/><circle cx="490" cy="160" r="14"/><circle cx="550" cy="160" r="14"/></g>
<circle cx="450" cy="54" r="15" fill="#f6e3c4" stroke="#d08a1d" stroke-width="2.5"/>
<g fill="#1d2a25" text-anchor="middle"><text x="370" y="165">1</text><text x="430" y="165">2</text><text x="490" y="165">3</text><text x="550" y="165">5</text><text x="450" y="59">4</text></g>
<text x="450" y="212" text-anchor="middle" fill="#2f8f5b">以后查 1、2、3 都只要 1 步</text>
</svg>

```python
class UnionFind:
    def __init__(self, n):
        self.parent = list(range(n))
        self.groups = n

    def find(self, x):
        root = x
        while self.parent[root] != root:
            root = self.parent[root]
        while self.parent[x] != root:
            self.parent[x], x = root, self.parent[x]
        return root

    def union(self, a, b):
        ra, rb = self.find(a), self.find(b)
        if ra == rb:
            return False
        self.parent[ra] = rb
        self.groups -= 1
        return True

uf = UnionFind(6)
uf.parent = [1, 2, 3, 3, 4, 5]
print(uf.find(0), uf.parent)
```

find 分两遍：第一遍找到代表；第二遍沿原路把每个元素的 parent 直接改成代表。这里手工设置了一条链 0 → 1 → 2 → 3，find(0) 返回 3，之后 parent 变成 `[3, 3, 3, 3, 4, 5]`。

再加上一个小技巧——合并时让**小树挂到大树下面**（按大小合并），两个技巧一起用，每次操作的平均代价小到几乎是常数，就算有上亿个元素也是如此。

## 用于判断图的连通

给出一张图的所有边，问它分成几块、某两点是否连通。对每条边做一次 union，最后数一数还剩几组：

```python
class UnionFind:
    def __init__(self, n):
        self.parent = list(range(n))
        self.groups = n

    def find(self, x):
        while self.parent[x] != x:
            self.parent[x] = self.parent[self.parent[x]]
            x = self.parent[x]
        return x

    def union(self, a, b):
        ra, rb = self.find(a), self.find(b)
        if ra == rb:
            return False
        self.parent[ra] = rb
        self.groups -= 1
        return True

uf = UnionFind(7)
for a, b in [(0, 1), (1, 2), (3, 4), (5, 6), (6, 5)]:
    uf.union(a, b)
print(uf.groups, uf.find(0) == uf.find(2), uf.find(2) == uf.find(3))
```

这个 find 用了路径压缩的一种简化写法：每走一步，顺手把当前元素挂到“爷爷”下面，同样能让树越来越矮。7 个点、经过合并后剩 3 组：{0, 1, 2}、{3, 4}、{5, 6}。打印 `3 True False`。

和上一课的 BFS 相比，并查集的好处是可以**边加边边回答**：边一条条到来时，不必每次重新遍历整张图。

## 用于求最小生成树

几个村庄要修路，使任意两个村庄都能互通，总造价最低。这就是**最小生成树**：在带权连通图中选出一些边，把所有顶点连起来、不形成环，且边权总和最小。

**克鲁斯卡尔（Kruskal）算法**：把所有边按权从小到大排序，依次考虑；如果这条边的两端还不连通，就选它（union）；如果已经连通，选它会形成环，跳过。判断“是否已经连通”正是并查集的拿手好戏。

```python
class UnionFind:
    def __init__(self, n):
        self.parent = list(range(n))

    def find(self, x):
        while self.parent[x] != x:
            self.parent[x] = self.parent[self.parent[x]]
            x = self.parent[x]
        return x

    def union(self, a, b):
        ra, rb = self.find(a), self.find(b)
        if ra == rb:
            return False
        self.parent[ra] = rb
        return True

names = "ABCDE"
edges = [(4, "A", "B"), (1, "A", "C"), (2, "B", "C"), (5, "B", "D"),
         (8, "C", "D"), (10, "C", "E"), (2, "D", "E")]
uf = UnionFind(5)
total, chosen = 0, []
for w, a, b in sorted(edges):
    if uf.union(names.index(a), names.index(b)):
        chosen.append(a + b)
        total += w
print(chosen, total)
```

依次考虑：A-C(1) 选；B-C(2) 选；D-E(2) 选；A-B(4) 两端已连通，跳过；B-D(5) 选，此时 5 个顶点已经全部连通。打印 `['AC', 'BC', 'DE', 'BD'] 10`。n 个顶点的生成树正好有 n - 1 条边。

## 常见错误

- 合并时写成 `parent[a] = b`，改的是元素本身而不是它的代表，原来那一组的其他元素没有跟过来。
- 判断同组时比较 `parent[a] == parent[b]`，而不是比较 `find(a) == find(b)`。
- 忘了路径压缩，在极端数据下退化成长链，变慢。

### 自测

1. parent = [0, 0, 1, 3]，find(2) 返回什么？元素 3 和 2 在同一组吗？
2. 对 5 个元素依次执行 union(0, 1)、union(2, 3)、union(1, 3)，还剩几组？
3. 克鲁斯卡尔算法遇到一条两端已经连通的边，为什么要跳过？

答案：1. 返回 0（2 → 1 → 0）；3 的代表是 3，不同组。2. 2 组：{0, 1, 2, 3} 和 {4}。3. 选了它就会形成环，而去掉环上的一条边仍然连通，只会增加总权重。
""",
        "计算复杂性与 NP": """## 解题难，验算容易

给你一道数独，可能要琢磨半小时；可如果别人递给你一份填好的答案，你一两分钟就能检查完每行、每列、每宫有没有重复。“找到答案”和“检查答案”的难度，可以天差地别。

这个朴素的观察，引出了计算机科学最著名的未解之谜。

## 能很快解决和能很快验证

先说清楚“很快”：运行时间是输入规模 n 的**多项式**，比如 O(n)、O(n^2)、O(n^3)，叫**多项式时间**。O(2^n)、O(n!) 这种指数级的不算，n 稍大就算不完。

例子：**子集和问题**。给一组整数和一个目标值，能否从中挑出几个数，使它们的和正好等于目标？

```python
from itertools import combinations

def verify(nums, chosen, target):
    return all(x in nums for x in chosen) and sum(chosen) == target

def solve(nums, target):
    for r in range(len(nums) + 1):
        for c in combinations(nums, r):
            if sum(c) == target:
                return c
    return None

nums = [3, 34, 4, 12, 5, 2]
print(verify(nums, (4, 5), 9), solve(nums, 9), solve(nums, 30))
```

`combinations(nums, r)` 列出从 nums 中取 r 个的所有组合。验证一个给出的答案，加一加、比一比，O(n) 就够了；但求解时，n 个数共有 2^n 种挑法，最坏要一一尝试。打印 `True (4, 5) None`：和为 9 可以（4 + 5），和为 30 不行。

n 每加 1，尝试次数就翻一倍：n = 20 约 100 万种，瞬间完成；n = 40 约 1.1 万亿种；n = 60 约 1.15×10^18 种，每秒检查 10 亿种也要 36 年多。

## P、NP 与 NP 完全

这里讨论的都是回答“是”或“否”的**判定问题**（如“能否凑出 9”）。

- **P 类**：能在多项式时间内**求解**的问题。例如排序、查找、两点间的最短路径、判断图是否连通——本课程前面学的大多属于此类。
- **NP 类**：给出一个答案，能在多项式时间内**验证**它对不对的问题。子集和、数独、旅行商（“是否存在总长不超过 L 的环游路线”）都属于 NP。P 中的问题当然也在 NP 中：能直接解出来，自然也能验证。
- **NP 完全**（NPC）：NP 中“最难”的一批问题。任何一个 NP 问题都能在多项式时间内**转化**成它。所以只要有一个 NP 完全问题找到了多项式时间的算法，所有 NP 问题就都能快速求解了。子集和、旅行商的判定版、图着色、布尔可满足性（SAT）、推广到 n×n 的数独，都是 NP 完全问题。人们已经发现了几千个。
- **NP 难**：至少和 NP 完全问题一样难，但本身不一定在 NP 中，比如“求出最短的旅行商路线”这种求最优值的版本。

<svg viewBox="0 0 640 280" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<ellipse cx="480" cy="150" rx="150" ry="85" fill="#d0453a" fill-opacity="0.12" stroke="#d0453a" stroke-width="2" stroke-dasharray="6,4"/>
<ellipse cx="220" cy="150" rx="210" ry="105" fill="#3a7bd5" fill-opacity="0.1" stroke="#3a7bd5" stroke-width="2"/>
<ellipse cx="135" cy="150" rx="95" ry="68" fill="#2f8f5b" fill-opacity="0.18" stroke="#2f8f5b" stroke-width="2"/>
<text x="135" y="128" text-anchor="middle" font-size="16" fill="#2f8f5b">P</text>
<text x="135" y="154" text-anchor="middle" fill="#1d2a25">排序、最短路径</text>
<text x="135" y="176" text-anchor="middle" fill="#1d2a25">连通性</text>
<text x="381" y="118" text-anchor="middle" fill="#1d2a25">NP 完全</text>
<g text-anchor="middle" font-size="13" fill="#1d2a25"><text x="381" y="144">子集和</text><text x="381" y="162">SAT</text><text x="381" y="180">旅行商判定</text></g>
<text x="220" y="34" text-anchor="middle" font-size="16" fill="#3a7bd5">NP：答案能快速验证</text>
<text x="540" y="104" text-anchor="middle" fill="#d0453a">NP 难</text>
<text x="545" y="150" text-anchor="middle" fill="#1d2a25">旅行商</text>
<text x="545" y="170" text-anchor="middle" fill="#1d2a25">（求最优）</text>
<text x="320" y="272" text-anchor="middle" fill="#1d2a25">人们普遍相信 P ≠ NP 时的样子；NP 完全 = 既在 NP 中、又是 NP 难</text>
</svg>

**P 是否等于 NP？** 也就是：凡是能快速验证的问题，是否都能快速求解？绝大多数研究者相信不相等，但五十多年来没有人能证明，它是数学界悬赏 100 万美元的七大难题之一。目前的实际情况是：对任何一个 NP 完全问题，都没有找到多项式时间的算法。现代密码学的安全性，也建立在“某些问题很难求解”的假设之上。

## 遇到 NP 难问题时的实际办法

排班、排课、物流配送路线、芯片布线……现实中 NP 难问题随处可见。认出一个问题是 NP 难的，意义在于：**别再浪费时间去找又快又一定最优的算法**，转而采用实际可行的办法：

1. **规模小就精确求解**：几十个元素以内，用回溯加剪枝，或专门的求解器（SAT 求解器、整数规划求解器），往往能在可接受的时间内算出最优解。
2. **近似算法**：放弃“最优”，保证结果与最优相差不超过一定比例。比如某些旅行商问题有算法能保证路线不超过最优的 1.5 倍。
3. **启发式方法**：贪心、局部搜索（不断微调，变好就保留）、模拟退火、遗传算法等，不保证最优，但通常很快就能得到相当好的解。
4. **利用特殊结构**：实际数据常常比最坏情况友好。比如背包问题中如果容量不大，动态规划 O(物品数 × 容量) 就很快。
5. **换个问题**：放宽条件或缩小范围，也许就变成了 P 类问题。

## 常见错误

- 以为 NP 是“非多项式”（Non-Polynomial）的意思，其实是“非确定性多项式”（Nondeterministic Polynomial），即答案能在多项式时间内验证。
- 以为 NP 完全的问题“不可能解出”：小规模或特殊情况完全可以，只是没有对所有情况都快速的通用算法。
- 看到指数级的暴力解法，就断定问题是 NP 难的：也许有聪明的多项式算法，比如最短路径。

### 自测

1. 判断一个列表是否已经排好序，属于 P 吗？
2. 有人宣称为某个 NP 完全问题找到了多项式时间算法，如果属实，意味着什么？
3. 公司要为 500 个送货点规划路线，你会怎么做？

答案：1. 属于，扫一遍 O(n) 即可。2. 意味着 P = NP，所有 NP 问题都能快速求解。3. 不求绝对最优，用启发式方法（如先贪心构造路线，再局部调整）或成熟的求解器，在合理时间内得到足够好的路线。
""",
        "操作系统": """## 电脑里的大管家

你一边听音乐，一边开着浏览器，后台还在下载文件。电脑里只有一个（或几个）处理器、一块内存、一块硬盘，却同时“伺候”着几十个程序，谁也不抢谁的。这背后是**操作系统**（Windows、macOS、Linux、Android……）在管理：它把硬件资源分配给各个程序，又给程序提供统一、方便的使用方式。你的 Python 程序打开文件、显示文字，其实都是在请操作系统代办。

## 进程和线程

- **进程**：一个正在运行的程序。双击打开一个程序，操作系统就创建一个进程，给它分配内存，记下它的状态。同一个程序开两次，就是两个进程。每个进程有自己独立的内存空间，一个进程崩溃，一般不会殃及其他进程。
- **线程**：进程里的一条执行路线。一个进程可以有多个线程，它们**共享**这个进程的内存，各自执行不同的任务。比如浏览器的一个线程处理你的点击，另一个线程在后台下载图片。

```python
import os
import threading

print("进程号：", os.getpid())
print("处理器核心数：", os.cpu_count())
print("当前线程：", threading.current_thread().name)
```

每次运行，操作系统都会分配一个新的进程号。在任务管理器（Windows）或活动监视器（macOS）里，能看到所有进程以及它们占用的处理器和内存。

## 怎样让多个程序轮流使用处理器

一个处理器核心同一时刻只能执行一个线程。操作系统的**调度器**把处理器时间切成很短的片段（**时间片**，通常几毫秒），让各个线程轮流使用。切换得足够快，人就感觉它们在同时运行。

<svg viewBox="0 0 600 220" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<text x="20" y="22" fill="#1d2a25">单核处理器上三个程序轮流运行（每格 10 毫秒）</text>
<g fill="#1d2a25"><text x="30" y="62">A</text><text x="30" y="102">B</text><text x="30" y="142">C</text></g>
<g fill="#3a7bd5"><rect x="80" y="44" width="70" height="26"/><rect x="290" y="44" width="70" height="26"/><rect x="500" y="44" width="70" height="26"/></g>
<g fill="#2f8f5b"><rect x="150" y="84" width="70" height="26"/><rect x="430" y="84" width="70" height="26"/></g>
<rect x="220" y="84" width="210" height="26" fill="#e8e8e8" stroke="#9a9a9a" stroke-dasharray="4,3"/>
<text x="325" y="102" text-anchor="middle" fill="#1d2a25">阻塞：等硬盘读数据</text>
<g fill="#d08a1d"><rect x="220" y="124" width="70" height="26"/><rect x="360" y="124" width="70" height="26"/></g>
<line x1="80" y1="168" x2="575" y2="168" stroke="#1d2a25" stroke-width="1.5"/>
<g fill="#1d2a25" font-size="13" text-anchor="middle"><text x="80" y="186">0</text><text x="150" y="186">10</text><text x="220" y="186">20</text><text x="290" y="186">30</text><text x="360" y="186">40</text><text x="430" y="186">50</text><text x="500" y="186">60</text><text x="570" y="186">70</text></g>
<text x="300" y="212" text-anchor="middle" fill="#1d2a25">B 等待期间不占处理器，让给 A 和 C；数据到了再回来排队</text>
</svg>

每个线程在几种状态之间转换：

- **运行**：正在处理器上执行；
- **就绪**：万事俱备，排队等处理器；
- **阻塞**：在等某件慢事完成，如读硬盘、等网络数据、等用户按键。这时让它占着处理器毫无意义，调度器就把处理器交给别人。

时间片用完，或者线程进入阻塞，操作系统就进行一次**上下文切换**：把当前线程的“现场”（各个寄存器的值、执行到哪一条指令）保存起来，再恢复下一个线程的现场。切换本身也要花时间，所以时间片不能太短。

## 虚拟内存

如果每个程序都直接使用物理内存的地址，它们会互相覆盖，一个有错误的程序就能破坏别人的数据。操作系统的做法是：给每个进程一套**虚拟地址**，仿佛整块内存都归它独有；再由处理器里的硬件，按操作系统维护的**页表**，把虚拟地址翻译成真正的物理地址。

<svg viewBox="0 0 600 250" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<defs><marker id="o33" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#1d2a25"/></marker></defs>
<g fill="#1d2a25" text-anchor="middle"><text x="80" y="24">进程 A 的虚拟页</text><text x="300" y="24">物理内存</text><text x="520" y="24">进程 B 的虚拟页</text></g>
<g fill="#eaf1fb" stroke="#3a7bd5" stroke-width="1.5"><rect x="40" y="40" width="80" height="30"/><rect x="40" y="70" width="80" height="30"/><rect x="40" y="100" width="80" height="30"/></g>
<g fill="#e9f5ee" stroke="#2f8f5b" stroke-width="1.5"><rect x="480" y="40" width="80" height="30"/><rect x="480" y="70" width="80" height="30"/><rect x="480" y="100" width="80" height="30"/></g>
<g fill="#ffffff" stroke="#1d2a25" stroke-width="1.5"><rect x="260" y="40" width="80" height="30"/><rect x="260" y="70" width="80" height="30"/><rect x="260" y="100" width="80" height="30"/><rect x="260" y="130" width="80" height="30"/><rect x="260" y="160" width="80" height="30"/></g>
<g fill="#1d2a25" text-anchor="middle" font-size="13"><text x="80" y="60">A 页 0</text><text x="80" y="90">A 页 1</text><text x="80" y="120">A 页 2</text><text x="520" y="60">B 页 0</text><text x="520" y="90">B 页 1</text><text x="520" y="120">B 页 2</text><text x="300" y="60">B 页 1</text><text x="300" y="90">A 页 0</text><text x="300" y="120">（空闲）</text><text x="300" y="150">A 页 2</text><text x="300" y="180">B 页 0</text></g>
<g stroke="#3a7bd5" stroke-width="1.5" marker-end="url(#o33)"><line x1="122" y1="55" x2="256" y2="85"/><line x1="122" y1="115" x2="256" y2="145"/></g>
<g stroke="#2f8f5b" stroke-width="1.5" marker-end="url(#o33)"><line x1="478" y1="55" x2="344" y2="175"/><line x1="478" y1="85" x2="344" y2="55"/></g>
<rect x="40" y="200" width="160" height="34" rx="6" fill="#fdf3e3" stroke="#d08a1d" stroke-width="1.5"/>
<text x="120" y="222" text-anchor="middle" fill="#1d2a25">硬盘：A 页 1</text>
<path d="M40,85 Q12,150 70,196" fill="none" stroke="#d08a1d" stroke-width="1.5" stroke-dasharray="4,3" marker-end="url(#o33)"/>
<rect x="420" y="200" width="160" height="34" rx="6" fill="#fdf3e3" stroke="#d08a1d" stroke-width="1.5"/>
<text x="500" y="222" text-anchor="middle" fill="#1d2a25">硬盘：B 页 2</text>
<line x1="520" y1="130" x2="500" y2="196" stroke="#d08a1d" stroke-width="1.5" stroke-dasharray="4,3" marker-end="url(#o33)"/>
<text x="300" y="222" text-anchor="middle" font-size="13" fill="#1d2a25">暂时不用的页放到硬盘</text>
</svg>

- 内存按固定大小（常见 4 KB）分成**页**。进程 A 和 B 都有自己的“页 0”，它们被映射到物理内存的不同位置，互不干扰；一个进程根本“看不见”别人的内存。
- 物理内存不够时，操作系统把暂时不用的页搬到硬盘上（Windows 叫页面文件，Linux 叫交换区），需要时再搬回来。所以程序可用的内存可以比实际装的内存条还大，代价是搬来搬去时会明显变慢——内存不够时电脑“卡”，往往就是这个原因。

## 文件系统

硬盘本身只是一大片编了号的存储块。**文件系统**（如 NTFS、APFS、ext4）在上面建立起我们熟悉的“文件夹和文件”的树形结构，并记录每个文件的名字、大小、修改时间、权限，以及它的内容存放在哪些块里。

```python
from pathlib import Path

p = Path("demo.txt")
p.write_text("文件系统记录了我的大小和修改时间", encoding="utf-8")
info = p.stat()
print(info.st_size, "字节")
for item in sorted(Path(".").iterdir()):
    print("文件夹" if item.is_dir() else "文件", item.name)
```

`stat()` 读取文件系统为这个文件记下的信息，`st_size` 是字节数：16 个汉字按 UTF-8 每个 3 字节，共 48 字节。`iterdir()` 列出文件夹里的内容。删除文件时，文件系统通常只是把这些块标记为“可以重用”，内容并没有立刻被抹掉，所以误删的文件有时还能恢复。

## 常见误解

- 以为多开几个程序就能让工作更快：单核上它们只是轮流运行，还多了切换的开销。
- 以为进程之间可以直接读写对方的变量：进程的内存是隔离的，要通过文件、网络、管道等方式通信；同一进程的线程才共享内存。
- 内存占满时，以为“还有虚拟内存，没关系”：频繁和硬盘交换会让一切变得极慢。

### 自测

1. 同一个浏览器打开两次，是几个进程？两个进程的变量能直接互相访问吗？
2. 一个线程正在等待网络数据，它处于什么状态？占用处理器吗？
3. 两个进程都访问“地址 1000”，读到的是同一个内存单元吗？

答案：1. 两个进程；不能，进程的内存相互隔离。2. 阻塞状态，不占用处理器。3. 一般不是，它们各自的虚拟地址 1000 被映射到不同的物理位置。
""",
        "计算机网络": """## 寄快递和上网

寄一个快递：把东西装进盒子，贴上收件人地址，交给快递公司；快递公司再装进大包，装上车，经过一个个中转站送到对方城市，最后送到收件人手上。网络传输数据的方式很像：数据被一层层**打包**，贴上各种“地址标签”，经过路上很多台设备的**转发**，到达目的地后再一层层**拆包**。

## 数据怎样分层打包传输

网络把复杂的任务分成几层，每层只管一件事，只和上下相邻的层打交道。常用的四层模型（TCP/IP 模型）：

<svg viewBox="0 0 600 260" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<g fill="#1d2a25"><text x="20" y="52">应用层</text><text x="20" y="102">传输层</text><text x="20" y="152">网络层</text><text x="20" y="202">链路层</text></g>
<rect x="330" y="32" width="200" height="30" fill="#fdf3e3" stroke="#d08a1d" stroke-width="1.5"/>
<text x="430" y="52" text-anchor="middle" fill="#1d2a25">数据：HTTP 请求</text>
<rect x="230" y="82" width="100" height="30" fill="#e9f5ee" stroke="#2f8f5b" stroke-width="1.5"/>
<rect x="330" y="82" width="200" height="30" fill="#fdf3e3" stroke="#d08a1d" stroke-width="1.5"/>
<text x="280" y="102" text-anchor="middle" fill="#1d2a25">TCP 头</text>
<text x="430" y="102" text-anchor="middle" fill="#1d2a25">数据</text>
<rect x="130" y="132" width="100" height="30" fill="#eaf1fb" stroke="#3a7bd5" stroke-width="1.5"/>
<rect x="230" y="132" width="100" height="30" fill="#e9f5ee" stroke="#2f8f5b" stroke-width="1.5"/>
<rect x="330" y="132" width="200" height="30" fill="#fdf3e3" stroke="#d08a1d" stroke-width="1.5"/>
<text x="180" y="152" text-anchor="middle" fill="#1d2a25">IP 头</text>
<text x="280" y="152" text-anchor="middle" fill="#1d2a25">TCP 头</text>
<text x="430" y="152" text-anchor="middle" fill="#1d2a25">数据</text>
<rect x="80" y="182" width="50" height="30" fill="#fbeeec" stroke="#d0453a" stroke-width="1.5"/>
<rect x="130" y="182" width="100" height="30" fill="#eaf1fb" stroke="#3a7bd5" stroke-width="1.5"/>
<rect x="230" y="182" width="100" height="30" fill="#e9f5ee" stroke="#2f8f5b" stroke-width="1.5"/>
<rect x="330" y="182" width="200" height="30" fill="#fdf3e3" stroke="#d08a1d" stroke-width="1.5"/>
<rect x="530" y="182" width="40" height="30" fill="#fbeeec" stroke="#d0453a" stroke-width="1.5"/>
<text x="105" y="202" text-anchor="middle" fill="#1d2a25">帧头</text>
<text x="180" y="202" text-anchor="middle" fill="#1d2a25">IP 头</text>
<text x="280" y="202" text-anchor="middle" fill="#1d2a25">TCP 头</text>
<text x="430" y="202" text-anchor="middle" fill="#1d2a25">数据</text>
<text x="550" y="202" text-anchor="middle" fill="#1d2a25">尾</text>
<text x="300" y="240" text-anchor="middle" fill="#1d2a25">发送时从上往下，每层加一个头；接收时从下往上，每层拆掉自己的头</text>
</svg>

- **应用层**：具体的应用协议，如网页用的 HTTP/HTTPS、邮件用的 SMTP。它关心“说什么”。
- **传输层**：TCP 或 UDP。用**端口号**把数据交给对方电脑上正确的程序，TCP 还负责可靠送达。
- **网络层**：IP 协议。用 **IP 地址**标明从哪台电脑发往哪台电脑，路上的**路由器**根据它决定往哪个方向转发。
- **链路层**：在一段具体的线路上（网线、Wi-Fi）把数据送到下一台设备。

大块的数据会被切成许多小**数据包**分别发送，各自可能走不同的路，到达后再拼起来。

## IP 地址、域名、端口

- **IP 地址**：网络上每台设备的“门牌号”。IPv4 写成 4 个 0 到 255 的数，如 `93.184.216.34`；IPv4 只有约 43 亿个，不够用了，于是有了更长的 IPv6。`127.0.0.1` 是特殊地址，永远指“本机自己”。
- **域名**：IP 地址不好记，于是起名字，如 `www.example.com`。**DNS**（域名系统）像一本电话簿，负责把域名查成 IP 地址。
- **端口**：一台电脑上同时运行着许多网络程序，端口号（0 到 65535）区分数据该交给谁，就像一栋楼里的房间号。网页服务器通常用 80（HTTP）和 443（HTTPS）端口。

**IP 地址 + 端口**，就确定了“哪台电脑上的哪个程序”。

## TCP 与 UDP

- **TCP**：可靠。通信前先“三次握手”建立连接（“你好，能听见吗？”“能，你能听见我吗？”“能”）；每个数据包有序号，对方收到要回复确认，丢了就重发，乱序了按序号排好。网页、文件传输、聊天消息都用 TCP。
- **UDP**：只管发出去，不建立连接，不确认、不重发。省事、延迟低，偶尔丢一点也没关系的场合用它：视频通话、直播、网络游戏、DNS 查询。

下面的程序在本机上建立一个 TCP 服务器和一个客户端，客户端发一句话，服务器转成大写再发回来。程序里用到线程，让服务器在后台等待，后面学并发时会细讲：

```python
import socket
import threading

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(("127.0.0.1", 0))
server.listen()
port = server.getsockname()[1]

def serve():
    conn, addr = server.accept()
    data = conn.recv(1024)
    conn.sendall(data.upper())
    conn.close()

t = threading.Thread(target=serve)
t.start()
client = socket.create_connection(("127.0.0.1", port))
client.sendall(b"hello, tcp")
print("端口", port > 0, "收到：", client.recv(1024))
client.close()
t.join()
server.close()
```

`SOCK_STREAM` 表示 TCP（UDP 是 `SOCK_DGRAM`）。`bind` 时端口写 0，让操作系统挑一个空闲端口。`b"..."` 是字节串：网络上传输的是字节，不是字符串。打印 `端口 True 收到： b'HELLO, TCP'`。

## 在浏览器里输入网址后发生了什么

输入 `https://www.example.com/index.html` 并回车：

1. **解析网址**：协议是 https，域名是 www.example.com，路径是 /index.html，端口默认 443。
2. **DNS 查询**：浏览器先查自己和操作系统的缓存，没有就问 DNS 服务器，得到服务器的 IP 地址。
3. **建立 TCP 连接**：与该 IP 的 443 端口三次握手。
4. **TLS 加密握手**：HTTPS 中的 S。双方验证证书、商量好密钥，之后的内容都加密传输，路上的人看不懂也改不了。
5. **发送 HTTP 请求**：如 `GET /index.html`，附带浏览器信息、Cookie 等。
6. **服务器处理并响应**：返回状态码（200 表示成功，404 表示找不到，500 表示服务器出错）和网页的 HTML。
7. **浏览器渲染**：解析 HTML，发现还需要 CSS、JavaScript、图片，再发出更多请求，最后把页面画出来。

这一切通常在一两秒内完成，其中每个数据包都经历了上面说的层层打包、转发和拆包。

## 常见误解

- 以为域名就是网站本身：域名只是名字，DNS 把它对应到 IP 地址，换了服务器只需改 DNS 记录。
- 以为 UDP 没用：对实时性要求高的应用，晚到的数据还不如不要。
- 以为 HTTPS 隐藏了你访问的网站：内容加密了，但你连接的是哪个服务器，网络运营方仍然能知道。

### 自测

1. 一台电脑上同时开着浏览器和聊天软件，收到的数据怎样分给正确的程序？
2. 在线视频通话通常用 TCP 还是 UDP？为什么？
3. 访问网站时，第一步需要把什么转换成什么？

答案：1. 靠端口号，每个程序使用不同的端口。2. 通常用 UDP，丢失少量数据只是画面略有瑕疵，而等待重传会造成卡顿。3. 通过 DNS 把域名转换成 IP 地址。
""",
        "数据库": """## 当 Excel 不够用的时候

Excel 记小账很方便；可几百万用户的网站，数据多到表格打不开，成千上万人同时读写，转账做到一半还可能断电。这要靠**数据库**，最常见的是**关系型数据库**，如 MySQL、PostgreSQL、SQLite。

## 用表存放数据

数据存在一张张**表**里：每一**行**是一条记录（一个学生），每一**列**是一个属性（姓名、班级），每列类型固定。

**主键**：值在整张表中唯一的列，用来准确地指出某一行，就像身份证号。学生表的 id 就是主键；姓名会重名，不适合。

**表之间的关联**：成绩表不必重复写姓名和班级，只记学生的 id。这一列叫**外键**，指向学生表的主键，需要时把两张表**连接**（JOIN）起来查。每个信息只存一份，改名字只改一处。

<svg viewBox="0 0 600 218" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<defs><marker id="d35" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#d0453a"/></marker></defs>
<text x="30" y="24" fill="#1d2a25">students 学生表</text>
<g fill="#ffffff" stroke="#1d2a25"><rect x="30" y="36" width="60" height="28" fill="#fdf3e3"/><rect x="90" y="36" width="80" height="28" fill="#eef0f2"/><rect x="170" y="36" width="60" height="28" fill="#eef0f2"/><rect x="30" y="64" width="60" height="28"/><rect x="90" y="64" width="80" height="28"/><rect x="170" y="64" width="60" height="28"/><rect x="30" y="92" width="60" height="28"/><rect x="90" y="92" width="80" height="28"/><rect x="170" y="92" width="60" height="28"/><rect x="30" y="120" width="60" height="28"/><rect x="90" y="120" width="80" height="28"/><rect x="170" y="120" width="60" height="28"/></g>
<g fill="#1d2a25" text-anchor="middle"><text x="60" y="55">id</text><text x="130" y="55">name</text><text x="200" y="55">class</text><text x="60" y="83">1</text><text x="130" y="83">小明</text><text x="200" y="83">1</text><text x="60" y="111">2</text><text x="130" y="111">小红</text><text x="200" y="111">2</text><text x="60" y="139">3</text><text x="130" y="139">小刚</text><text x="200" y="139">1</text></g>
<text x="60" y="170" text-anchor="middle" fill="#d08a1d">主键</text>
<text x="330" y="24" fill="#1d2a25">scores 成绩表</text>
<g fill="#ffffff" stroke="#1d2a25"><rect x="330" y="36" width="100" height="28" fill="#fbeeec"/><rect x="430" y="36" width="80" height="28" fill="#eef0f2"/><rect x="510" y="36" width="60" height="28" fill="#eef0f2"/><rect x="330" y="64" width="100" height="28"/><rect x="430" y="64" width="80" height="28"/><rect x="510" y="64" width="60" height="28"/><rect x="330" y="92" width="100" height="28"/><rect x="430" y="92" width="80" height="28"/><rect x="510" y="92" width="60" height="28"/><rect x="330" y="120" width="100" height="28"/><rect x="430" y="120" width="80" height="28"/><rect x="510" y="120" width="60" height="28"/></g>
<g fill="#1d2a25" text-anchor="middle"><text x="380" y="55">student_id</text><text x="470" y="55">subject</text><text x="540" y="55">score</text><text x="380" y="83">1</text><text x="470" y="83">数学</text><text x="540" y="83">92</text><text x="380" y="111">2</text><text x="470" y="111">数学</text><text x="540" y="111">78</text><text x="380" y="139">3</text><text x="470" y="139">数学</text><text x="540" y="139">88</text></g>
<text x="380" y="172" text-anchor="middle" fill="#d0453a">外键：指向学生表的 id</text>
<path d="M330,106 L234,106" fill="none" stroke="#d0453a" stroke-width="2" stroke-dasharray="5,3" marker-end="url(#d35)"/>
<text x="300" y="206" text-anchor="middle" fill="#1d2a25">成绩表只存学生 id，姓名和班级只在学生表里存一份</text>
</svg>

## SQL 的增删改查

操作数据库用 **SQL** 语言。Python 自带 SQLite（`sqlite3` 模块），不用安装就能练习。`":memory:"` 表示建在内存里；换成文件名就存到硬盘上。

```python
import sqlite3

db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE students (id INTEGER PRIMARY KEY, name TEXT NOT NULL, class INTEGER)")
db.execute("CREATE TABLE scores (student_id INTEGER REFERENCES students(id), subject TEXT, score INTEGER)")
db.executemany("INSERT INTO students VALUES (?, ?, ?)", [(1, "小明", 1), (2, "小红", 2), (3, "小刚", 1)])
db.executemany("INSERT INTO scores VALUES (?, ?, ?)", [(1, "数学", 92), (2, "数学", 78), (3, "数学", 88)])

print(db.execute("SELECT name FROM students WHERE class = 1 ORDER BY id").fetchall())
db.execute("UPDATE scores SET score = 81 WHERE student_id = 2 AND subject = '数学'")
rows = db.execute('''
    SELECT s.name, c.subject, c.score
    FROM students s JOIN scores c ON s.id = c.student_id
    WHERE c.score >= 80 ORDER BY c.score DESC''').fetchall()
print(rows)
print(db.execute("SELECT AVG(score), MAX(score) FROM scores").fetchone())
```

- `CREATE TABLE` 建表；`PRIMARY KEY` 指定主键，`REFERENCES` 声明外键。
- **增** `INSERT INTO 表 VALUES (...)`，`?` 是占位符，值单独传入。
- **查** `SELECT 列 FROM 表 WHERE 条件 ORDER BY 列`：查出 1 班的小明、小刚。
- **改** `UPDATE 表 SET 列 = 值 WHERE 条件`；**删** `DELETE FROM 表 WHERE 条件`。忘写 WHERE 会改掉或删掉**整张表**！
- `JOIN ... ON` 按外键把两张表连起来，得到小明 92、小刚 88、小红 81 三行。
- `AVG`、`MAX`、`COUNT` 等汇总函数：平均 87.0，最高 92。

## 索引为什么让查询变快

没有索引时，`WHERE student_id = 2` 只能把整张表从头扫到尾，O(n)。**索引**像书后的索引页：数据库另外维护一个按 student_id 排好序的结构（通常是 B 树，一种多叉的平衡搜索树），查找变成 O(log n)，100 万行只需比较二十来次。

```python
import sqlite3

db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE scores (student_id INTEGER, score INTEGER)")
db.executemany("INSERT INTO scores VALUES (?, ?)", [(i, i % 100) for i in range(100000)])
plan = "EXPLAIN QUERY PLAN SELECT score FROM scores WHERE student_id = 4242"
print(db.execute(plan).fetchall()[0][-1])
db.execute("CREATE INDEX idx_student ON scores(student_id)")
print(db.execute(plan).fetchall()[0][-1])
```

`EXPLAIN QUERY PLAN` 让数据库说出执行计划：建索引前是 `SCAN scores`（全表扫描），建索引后变成 `SEARCH scores USING INDEX idx_student (student_id=?)`。索引要占空间，每次插入、修改也要更新它，所以只给常在 WHERE、JOIN 里出现的列建；主键自带索引。

## 事务

转账要甲减 80、乙加 80，只做一半就出错，钱就凭空消失或多出来。**事务**把几条操作打包：要么**全部成功**（提交，commit），要么**全部撤销**（回滚，rollback）。

```python
import sqlite3

db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE accounts (name TEXT PRIMARY KEY, balance INTEGER CHECK (balance >= 0))")
db.executemany("INSERT INTO accounts VALUES (?, ?)", [("甲", 100), ("乙", 50)])
db.commit()

for amount in (150, 80):
    try:
        with db:
            db.execute("UPDATE accounts SET balance = balance + ? WHERE name = '乙'", (amount,))
            db.execute("UPDATE accounts SET balance = balance - ? WHERE name = '甲'", (amount,))
    except sqlite3.IntegrityError:
        print("余额不足，已回滚")
    print(db.execute("SELECT * FROM accounts").fetchall())
```

`CHECK (balance >= 0)` 规定余额不能为负；`(amount,)` 是只有一个元素的元组。第一次转 150：乙先加了 150，甲减 150 违反规则而报错，`with db:` 自动回滚，乙加的钱也被撤销，仍是 100 和 50。第二次转 80 成功，变成 20 和 130。事务还保证**隔离**（多人同时操作互不干扰）和**持久**（提交后断电不丢）。

## 常见错误

- 把用户输入拼接进 SQL 字符串，造成“SQL 注入”漏洞；一律用 `?` 占位符。
- 同一信息存在多张表里，改了一处忘了另一处，数据前后矛盾。

### 自测

1. 写出 SQL：查出 scores 表中分数低于 60 的所有记录。
2. 为什么学生表的主键用 id 而不用姓名？
3. 事务中的第二条语句失败了，第一条语句的修改会怎样？

答案：1. `SELECT * FROM scores WHERE score < 60;` 2. 姓名可能重复，主键必须唯一。3. 被回滚，数据库回到事务开始前的状态。
""",
        "并发": """## 一边烧水一边切菜

做饭时，你会先把水烧上，趁水还没开去切菜。一个人同时推进几件事，这就是**并发**。关键在于：很多任务的大部分时间在**等待**（等水开、等网页响应、等硬盘），等待时可以去做别的事。

- **并发**：在一段时间内同时推进多个任务，可以是一个人轮流做（单核上的轮流运行）。
- **并行**：真正在同一时刻做多件事，需要多个人（多个处理器核心）。

程序里常用**多线程**实现并发：几个线程共享同一个进程的内存，各自执行一段代码。

## 多线程的基本用法

```python
import threading
import time

def download(name, seconds):
    time.sleep(seconds)
    print("下载完成", name)

start = time.perf_counter()
threads = [threading.Thread(target=download, args=(f"文件{i}", 0.3)) for i in range(3)]
for t in threads:
    t.start()
for t in threads:
    t.join()
print(f"共用时 {time.perf_counter() - start:.1f} 秒")
```

`Thread(target=函数, args=参数)` 创建线程，`start()` 开始运行，`join()` 等它结束，`sleep` 模拟等待网络。三个下载各等 0.3 秒，但同时在等，总共约 0.3 秒而不是 0.9 秒。

注意：标准的 Python 解释器有一把“全局解释器锁”（GIL），同一时刻只有一个线程在执行 Python 代码。所以多线程适合**等待多**的任务；要让多个核心同时做**大量计算**，用 `multiprocessing` 模块开多个进程。

## 共享数据时的竞争问题

线程共享内存，方便又危险。模拟两人同时从余额 100 元的账户各取 80 元：

```python
import threading
import time

balance = 100

def withdraw(amount):
    global balance
    if balance >= amount:
        time.sleep(0.01)
        balance -= amount
        print("取出", amount)

t1 = threading.Thread(target=withdraw, args=(80,))
t2 = threading.Thread(target=withdraw, args=(80,))
t1.start(); t2.start()
t1.join(); t2.join()
print("余额：", balance)
```

`global balance` 表示修改函数外面的 balance；分号把两条短语句写在一行。`sleep(0.01)` 模拟“查完余额、扣款之前”的耽搁。两个线程都看到余额 100 ≥ 80，都放行，取走 160 元，余额 -60。

这叫**竞争条件**：结果取决于线程执行的先后。现实中问题出现得很随机，可能一万次才出一次错，极难调试。连 `count += 1` 也不安全，它其实是“读出、加 1、写回”三步，两个线程的步骤可能交错。

<svg viewBox="0 0 600 220" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<text x="20" y="24" fill="#1d2a25">没有锁：两个线程的步骤交错</text>
<g fill="#1d2a25"><text x="20" y="62">线程 1</text><text x="20" y="112">线程 2</text></g>
<g fill="#eaf1fb" stroke="#3a7bd5" stroke-width="1.5"><rect x="90" y="44" width="130" height="28" rx="4"/><rect x="370" y="44" width="130" height="28" rx="4"/></g>
<g fill="#e9f5ee" stroke="#2f8f5b" stroke-width="1.5"><rect x="230" y="94" width="130" height="28" rx="4"/><rect x="440" y="94" width="130" height="28" rx="4"/></g>
<g fill="#1d2a25" text-anchor="middle" font-size="13"><text x="155" y="63">查余额：100 够</text><text x="435" y="63">扣 80 → 20</text><text x="295" y="113">查余额：100 够</text><text x="505" y="113">扣 80 → -60</text></g>
<line x1="90" y1="140" x2="580" y2="140" stroke="#1d2a25" stroke-width="1.5"/>
<text x="580" y="158" text-anchor="end" font-size="13" fill="#1d2a25">时间 →</text>
<text x="20" y="190" fill="#d0453a">两个线程都在对方扣款之前查了余额，都以为“够”</text>
<text x="20" y="212" fill="#2f8f5b">加锁后，“查余额 + 扣款”成为一个整体，另一个线程只能等它做完</text>
</svg>

## 锁

办法是给“检查并修改”这段代码加一把**锁**（互斥锁）：同一时刻只有一个线程能拿到锁，其他线程走到这里就排队等着。

```python
import threading
import time

balance = 100
lock = threading.Lock()

def withdraw(amount):
    global balance
    with lock:
        if balance >= amount:
            time.sleep(0.01)
            balance -= amount
            print("取出", amount)
        else:
            print("余额不足")

threads = [threading.Thread(target=withdraw, args=(80,)) for _ in range(2)]
for t in threads:
    t.start()
for t in threads:
    t.join()
print("余额：", balance)
```

`with lock:` 进入时拿锁、离开时自动释放。现在一个线程取出 80，另一个看到余额只剩 20，打印“余额不足”，最终余额 20。被锁保护的代码段应尽量短，否则大家都在排队，并发就失去了意义。

## 死锁

锁也会带来新问题。线程 1 拿着锁 A、等锁 B；线程 2 拿着锁 B、等锁 A。两人互相等对方先放手，谁也动不了，这就是**死锁**。下面的程序给等待设了时限来暴露它：

```python
import threading
import time

lock_a = threading.Lock()
lock_b = threading.Lock()

def worker(first, second, name, wait):
    with first:
        time.sleep(0.1)
        if second.acquire(timeout=wait):
            second.release()
            print(name, "完成")
        else:
            print(name, "等不到第二把锁")

t1 = threading.Thread(target=worker, args=(lock_a, lock_b, "线程1", 1))
t2 = threading.Thread(target=worker, args=(lock_b, lock_a, "线程2", 3))
t1.start(); t2.start()
t1.join(); t2.join()
```

线程 1 等了 1 秒拿不到锁 B，打印“等不到第二把锁”，放弃并放开锁 A；线程 2 这才拿到 A，打印“完成”。真正的死锁没有超时，两个线程会永远卡住。避免死锁最简单的规则：**所有线程都按同一个顺序拿锁**（都先拿 A 再拿 B）。更根本的是尽量不共享数据，用 `queue.Queue` 在线程间传递消息。

## 异步编程的思路

开成千上万个线程代价太大。对大量“等网络”的任务，还有一种思路：**异步**。只用一个线程，任务遇到等待就主动交出控制权，由**事件循环**去运行别的任务。就像一个服务员照看很多桌：点完菜交给厨房，转身去招呼下一桌。

```python
import asyncio
import time

async def fetch(name, seconds):
    await asyncio.sleep(seconds)
    return f"{name} 完成"

async def main():
    start = time.perf_counter()
    results = await asyncio.gather(fetch("网页A", 0.3), fetch("网页B", 0.3), fetch("网页C", 0.3))
    print(results, f"{time.perf_counter() - start:.1f} 秒")

asyncio.run(main())
```

`async def` 定义可以暂停的函数；`await` 表示“在这里等，等的时候让别人先跑”；`asyncio.gather` 让几个任务同时进行，约 0.3 秒全部完成。异步任务只在 `await` 处切换，竞争问题少得多；但某个任务若做长时间计算、不 await，就会把大家都堵住。

## 常见错误

- 多个线程修改同一个变量却不加锁。
- 嵌套使用多把锁，拿锁的顺序不一致，导致死锁。

### 自测

1. 单核电脑能实现并发吗？能实现并行吗？
2. 两个线程各执行 1000 次 `count += 1`，不加锁，结果一定是 2000 吗？
3. 线程 1 先拿锁 A 再拿锁 B，线程 2 应该按什么顺序拿锁才能避免死锁？

答案：1. 能并发（轮流运行），不能并行。2. 不一定，可能因为竞争而小于 2000。3. 也先拿 A 再拿 B。
""",
        "编译与解释": """## 两种翻译方式

一本英文小说要给中文读者看，有两种办法：请人把整本书**事先翻译**好，印成中文版，读者拿到就读；或者请一位**同声传译**，读者读到哪里，他翻译到哪里。前者读得快，但改一个字就要重新排版印刷；后者随时可改，但每次阅读都要现场翻译，慢一些。

程序也是这样。第一课讲过，处理器只认机器码，源代码必须翻译：

- **编译型语言**（C、C++、Go、Rust）：用**编译器**事先把整个程序翻译成机器码，生成可执行文件。运行快；但每改一次都要重新编译，而且生成的文件只能在特定的处理器和操作系统上运行。很多错误在编译时就能发现。
- **解释型语言**（Python、JavaScript、Ruby）：由**解释器**一边读一边执行。改完马上就能运行，同一份代码到处都能跑；但执行时要做翻译工作，比较慢。

这不是语言本身的属性，而是实现方式。实际上两者之间还有很多中间形态，下面会看到。

## 编译的三个主要步骤

无论编译器还是解释器，读懂源代码的过程都大同小异。以 `y = 2 * (7 - 3) + 10 / 5` 为例：

**1. 词法分析**：把一串字符切成一个个有意义的“词”，叫**记号**（token），去掉空格和注释。

```python
import io
import tokenize

src = "y = 2 * (7 - 3) + 10 / 5"
tokens = [t.string for t in tokenize.generate_tokens(io.StringIO(src).readline) if t.string.strip()]
print(tokens, len(tokens))
```

用 Python 自带的 tokenize 模块，得到 y、=、2、*、(、7、-、3、)、+、10、/、5，共 13 个记号。拼错的变量名在这一步还看不出问题，但 `2 $ 3` 这样不认识的符号就会报错。

**2. 语法分析**：按语法规则把记号组织成一棵**语法树**，体现运算的结构和优先级：乘除比加减先算，括号里的最先算。少了一个右括号这类 SyntaxError，就是在这一步发现的。

<svg viewBox="0 0 600 300" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<g stroke="#1d2a25" stroke-width="1.5"><line x1="300" y1="40" x2="180" y2="94"/><line x1="300" y1="40" x2="420" y2="94"/><line x1="420" y1="94" x2="330" y2="152"/><line x1="420" y1="94" x2="510" y2="152"/><line x1="330" y1="152" x2="270" y2="210"/><line x1="330" y1="152" x2="390" y2="210"/><line x1="510" y1="152" x2="470" y2="210"/><line x1="510" y1="152" x2="550" y2="210"/><line x1="390" y1="210" x2="350" y2="266"/><line x1="390" y1="210" x2="430" y2="266"/></g>
<g fill="#f6e3c4" stroke="#d08a1d" stroke-width="2"><circle cx="300" cy="40" r="17"/><circle cx="420" cy="94" r="17"/><circle cx="330" cy="152" r="17"/><circle cx="510" cy="152" r="17"/><circle cx="390" cy="210" r="17"/></g>
<g fill="#eaf1fb" stroke="#3a7bd5" stroke-width="2"><circle cx="180" cy="94" r="17"/><circle cx="270" cy="210" r="17"/><circle cx="470" cy="210" r="17"/><circle cx="550" cy="210" r="17"/><circle cx="350" cy="266" r="17"/><circle cx="430" cy="266" r="17"/></g>
<g fill="#1d2a25" text-anchor="middle" font-size="16"><text x="300" y="46">=</text><text x="420" y="100">+</text><text x="330" y="158">*</text><text x="510" y="158">/</text><text x="390" y="216">-</text><text x="180" y="100">y</text><text x="270" y="216">2</text><text x="470" y="215">10</text><text x="550" y="216">5</text><text x="350" y="272">7</text><text x="430" y="272">3</text></g>
<g fill="#1d2a25"><text x="20" y="150">从下往上算：</text><text x="20" y="174">7 - 3 = 4</text><text x="20" y="198">2 * 4 = 8</text><text x="20" y="222">10 / 5 = 2.0</text><text x="20" y="246">8 + 2.0 = 10.0</text><text x="20" y="270">存入 y</text></g>
<text x="20" y="30" fill="#d08a1d">橙色：运算</text>
<text x="20" y="54" fill="#3a7bd5">蓝色：变量和数</text>
<text x="470" y="40" fill="#1d2a25">括号不见了：</text>
<text x="470" y="62" fill="#1d2a25">结构本身就</text>
<text x="470" y="84" fill="#1d2a25">表示了先后</text>
</svg>

**3. 生成代码**：遍历语法树，生成目标代码——编译器生成机器码，Python 生成**字节码**。生成之前，编译器通常还会做**优化**，比如发现 `7 - 3` 全是常数，直接算成 4。

## 自己写一个小计算器

用学过的递归，就能写出词法分析和语法分析。下面的计算器支持加减乘除和括号，边分析边计算：

```python
import re

def tokenize(src):
    return re.findall(r"\\d+\\.?\\d*|[-+*/()]", src)

def evaluate(src):
    tokens = tokenize(src)
    pos = 0

    def peek():
        return tokens[pos] if pos < len(tokens) else None

    def take():
        nonlocal pos
        pos += 1
        return tokens[pos - 1]

    def expr():
        value = term()
        while peek() in ("+", "-"):
            value = value + term() if take() == "+" else value - term()
        return value

    def term():
        value = factor()
        while peek() in ("*", "/"):
            value = value * factor() if take() == "*" else value / factor()
        return value

    def factor():
        tok = take()
        if tok == "(":
            value = expr()
            take()
            return value
        return float(tok)

    return expr()

print(evaluate("2 * (7 - 3) + 10 / 5"), evaluate("(1 + 2) * (3 + 4)"))
```

三个函数对应三条语法规则：**表达式**是若干**项**用加减连起来；**项**是若干**因子**用乘除连起来；**因子**是一个数或者括号里的表达式。因为乘除在更深的一层处理，自然比加减先算；括号又回到 expr，自然最先算。`nonlocal pos` 表示要修改外层函数的变量 pos。打印 `10.0 21.0`。真正的编译器只是规则多得多，原理相同。

## 虚拟机和即时编译

Python 其实是“先编译、再解释”：先把源代码编译成字节码（存在 `__pycache__` 文件夹里的 .pyc 文件就是它），再由 **Python 虚拟机**一条条执行。字节码是为一台“虚构的机器”设计的指令，不依赖具体的处理器，所以同一份字节码到哪里都能跑。

```python
import dis

def f(x):
    return x * 2 + 1

dis.dis(f)
```

`dis` 模块能显示一个函数的字节码，大致是：`LOAD_FAST x`（把 x 放上栈）、`LOAD_CONST 2`、`BINARY_OP *`（取出两个数相乘，结果放回栈）、`LOAD_CONST 1`、`BINARY_OP +`、`RETURN_VALUE`。这台虚拟机是用栈来计算的，不同的 Python 版本，指令名称会略有差别。

Java 和 C# 也是编译成字节码、在虚拟机上运行。虚拟机还能使用**即时编译**（JIT）：在运行时监视哪些代码被反复执行（“热点”），把它们编译成真正的机器码，之后直接运行机器码。这样既保留了“一次编译、到处运行”的方便，速度又接近编译型语言。浏览器里的 JavaScript 引擎、Java 虚拟机、Python 的另一个实现 PyPy 都用了 JIT，较新版本的 Python 也在尝试加入它。

## 常见误解

- 以为解释型语言写的程序没法发布：可以连同解释器一起打包，或者发布字节码。
- 以为编译通过就没有错误：编译器只能查出语法和部分类型错误，逻辑错误照样存在，所以仍然需要测试。
- 以为 Python 慢就不能做大事：真正耗时的部分（如 numpy 的数值计算）往往是用 C 编写、编译好的库在执行。

### 自测

1. `x = (1 + 2` 少了右括号，会在哪个阶段被发现？
2. 为什么同一个 .exe 文件不能直接在 Mac 上运行，而同一个 .py 文件可以？
3. 即时编译编译的是哪些代码？

答案：1. 语法分析阶段，报 SyntaxError。2. .exe 是为特定处理器和操作系统生成的机器码；.py 由各个平台上的 Python 解释器各自翻译执行。3. 运行时被反复执行的热点代码。
""",
    },
}
