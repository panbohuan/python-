from pathlib import Path
path_1 = Path('pi_digits.txt')
content = path_1.read_text().rstrip()
'''read 函数用于读取文件中的所有内容'''
print(content)
'''在输出的字符串后会有一个空行'''
'''在content后面加上函数来去除'''
print('hello world\n')

lines = content.splitlines()
'''创建一个名为lines的列表  利用splitlines()函数'''
for line in lines:
    print(line)

pi_string = ''
'''python将所有文件文本读取为字符串'''
for line in lines:
    pi_string += line.strip()
print(pi_string)
print(len(pi_string))
