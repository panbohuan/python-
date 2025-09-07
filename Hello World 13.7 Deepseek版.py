sandwich_orders = ['aaa', 'sss', 'ddd', 'fff', 'ggg', 'pastrami', 'pastrami', 'pastrami']
finished_orders = []

# 提前处理pastrami危机
print("【紧急通知】五香烟熏牛肉(pastrami)已被华科食堂抢光！")
sandwich_orders = [s for s in sandwich_orders if s != 'pastrami']

# 人类友好点单系统
while True:
    print(f"\n今日可选：{', '.join(sandwich_orders)}")
    order = input("点啥？(输入quit结束) ").strip()

    if order == 'quit':
        break
    elif order not in sandwich_orders:
        print("没有！别闹！")
    else:
        finished_orders.append(order)
        print(f"已添加 {order} 三明治！")

# 最终输出
print("\n您点的：", ' + '.join(finished_orders))
print("祝您用餐愉快（反正比华科食堂强）")