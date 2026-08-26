#时间复杂度
"""
什么是时间复杂度
    就是衡量一个程序运行快慢的指标
"""
#如果有a+b+c = 100，a的平方+b的平方 = c的平方，
#并且a,b,c都是自然数，使用python来求a,b,c的值
# import time
# #获取开始时间
# start_time = time.time()
# for a in range(1001):
#     for b in range(1001):
#         for c in range(1001):
#             if a+b+c == 1000 and a*a+b*b == c*c:
#                 print(a,b,c)
# #获取程序执行时间
# end_time = time.time()
# print("程序执行时间:",end_time-start_time)

#空间复杂度
"""
空间复杂度就是衡量一个程序占用内存多少的指标
"""
import time
start_time = time.time()
#直接打印，不存储结果
for a in range(1001):
    for b in range(1001):
        c = 1000-a-b
        if a*a+b*b == c*c:
            print(a,b,c)
end_time = time.time()
print("程序执行时间:",end_time-start_time)
print("空间复杂度：0(1),只用了a,b,c三个遍历，几乎不占用内存")
print()

#开始时间
start_time2 = time.time()
res = []
for a in range(1001):
    for b in range(1001):
        c = 1000-a-b
        if a*a+b*b == c*c:
            #存储所有结果
            res.append((a,b,c))
#打印列表中的结果
print(res)
for result in res:
    print(f"a:{result[0]},b:{result[1]},c:{result[2]}")
end_time2 = time.time()
print("程序运行时间:",end_time2-start_time2)
print("空间复杂度：0(n),存储了所有结果到列表，占用内存较大")