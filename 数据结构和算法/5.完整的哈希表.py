"""
哈希表由很多节点组成，每个节点保存一个键(key)和一个值(value)，
并且可以指向下一个节点(哈希地址冲突)
哈希表的每一个存储单元叫做"节点"(Node)
每个节点包含：键(key)、值(value)、指向下一个节点的指针
哈希表需要一个数组来存储数据，还需要记录容量，实际元素个数和负载因子
"""
#节点类——存储的键值对
class Node:
    def __init__(self,key,value,next = None):
        #节点的键
        self.key = key
        #节点的值
        self.value = value
        #节点的下一个指针
        self.next = next
#创建哈希表类
class HashTable:
    def __init__(self):
        #数组的初始容量为8
        self.__capacity = 8
        #实际存储的元素个数
        self.__size = 0
        #负载因子，用来自动扩容
        self.__load_factor = 0.7
        #创建一个数组
        self.__table = [None]*self.__capacity
    #获取长度
    @property
    def size(self):
        return self.__size
    #判断哈希表是否为空
    def is_empty(self):
        return self.__size == 0
    #定义哈希函数
    """
    哈希函数：根据key计算数组索引
    实现思路：
        1.用python内置的hash()函数计算key的哈希值(一个整数)
        2.对容量取模(%),确保结果在[0,self.__capacity-1]范围内
    说明：
        hash(key)是python中内置函数，
        可以对字符串、数字等计算出一个整数哈希值
        %是取模运算符，保证索引不会超出数组的长度
        不同的键可能得到相同的索引，这个就是哈希冲突
    """
    def __hash(self,key):
        return int(hash(key)%self.__capacity)
    #哈希表插入键值对函数
    """
    put方法首先计算索引，检查该位置是否有节点
    如果该位置是None，直接放入新节点，size+1
    如果该位置已经有节点，遍历链表
        如果找到相同键名，更新值，不用增加size长度
        如果没有找到相同键名，追加新节点到链表的末尾，size+1
    """
    def put(self,key,value):
        #1.计算索引
        index = self.__hash(key)
        #2.创建新节点
        new_node = Node(key,value)
        #3.判断如果当前插入的位置为空，就直接插入
        if self.__table[index] is None:
            self.__table[index] = new_node
            self.__size += 1
            print(f"插入{key},{value}到索引{index}位置")
            return
        #4.如果插入的位置不为空，说明发生冲突，遍历链表，比对键名是否相同，
        #  如果相同那么只要替换值
        current = self.__table[index]
        while current:
            #1.判断键名是否存在，如果键名存在则更新值
            if current.key == key:
                current.value = value
                print(f"更新{key},{value}到索引{index}位置")
            #2.如果键名不存在，则把新节点插入到链表
            if current.next is None:
                break
            current = current.next
        #键名不存在，就将新节点插入到链表的末尾
        current.next = new_node
        #哈希表中保存的数据+1
        self.__size += 1
        print(f"插入{key},{value}到索引{index}的链表结尾")
    #通过键名取值功能
