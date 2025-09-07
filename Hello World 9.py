"""list 代码练习"""

motorcycles = ["ass","sss","dss"]    # 创造list
print(motorcycles)

print(motorcycles[2])    # 利用 del 删除元素  # 根据引索
del motorcycles[0]
print(motorcycles)

motorcycles.append("fss")     # 增加元素
print(motorcycles)

motorcycles[1] = "gss"   # 改变元素   用 =
print(motorcycles)

motorcycles.insert(2,"hss")    #利用 insert 插入
print(motorcycles)

object = motorcycles.pop(0)       # 利用 pop 弹出 后使用     利用变量
print(f"\n{motorcycles}")        #如何利用 换行
print(object)

object_2 = motorcycles[2].title()
print(object_2)

motorcycles.remove("gss")    # 利用 remove 知道具体元素
print(motorcycles)

for name in motorcycles:     # 历遍 list
    print(f"Hello {name.title()}")

# 管理 列表
motorcycles.append("jss")
motorcycles.append("kss")
print(motorcycles)
motorcycles.sort()                  #顺序排列  永久排列
print(motorcycles)
motorcycles.sort(reverse = True)       # 倒序排列
print(motorcycles)

print(sorted(motorcycles))        #暂时排列  sorted()
sorted(motorcycles,reverse = True)         # 倒序 临时排列
print(motorcycles)

'''单纯反转列表'''
print(motorcycles)
motorcycles.reverse()          # 利用 reverse()
print(motorcycles)

'''获取列表长度'''           # 列表内元素个数
print(len(motorcycles))