"""
完整的动态数组
"""
class Array:
    def __init__(self):
        #私有属性：容量，元素个数，初始数据
        self.__capacity = 8
        self.__size = 0
        self.__items = [0]*self.__capacity  #也是每个元素
    #========基本属性========
    #返回数组容量
    @property
    def capacity(self):
        return self.__capacity
    # 返回元素个数
    @property
    def size(self):
        return self.__size
    #判断数组是否为空
    def is_empty(self):
        return self.__size == 0
    #判断数组是否为满
    def is_full(self):
        return self.__size == self.__capacity
    #扩容
    def __grow(self):
        #容量翻倍
        new_capacity = self.__capacity*2
        #初始数据翻倍
        new_items = [0]*new_capacity
        #拷贝旧数据
        for i in range(self.__size):
            new_items[i] = self.__items[i]
        self.__capacity = new_capacity
        self.__items = new_items
    #遍历
    def for_each(self,func):
        for i in range(self.__size):
            #对每一个元素执行函数
            func(self.__items[i])
    #打印
    def __str__(self):
        if self.is_empty():
            return "[]"
        result = "["
        for i in range(self.__size):
            result += str(self.__items[i])
            if i != self.__size-1:
                result += ", "
        result += "]"
        return result
    #交互式环境的显示
    def __repr__(self):
        return self.__str__()
    #转换为Python列表
    def to_list(self):
        result = []
        for i in range(self.__size):
            result.append(self.__items[i])
        return result
    #查找元素，返回第一次出现的索引
    def find(self,item):
        for i in range(self.__size):
            if self.__items[i] == item:
                return i
        return -1
    #判断元素是否存在
    def contains(self,item):
        return self.find(item) != -1
    #添加元素
    def append(self,item):
        if self.is_full():
            self.__grow()
        self.__items[self.__size] = item
        self.__size += 1
    #在指定位置添加元素
    def insert(self,index,item):
        if index < 0 or index > self.__size:
            raise IndexError(f"索引{index}超出范围")
        if self.is_full():
            self.__grow()
        #从后往前移动元素
        for i in range(index,self.__size,-1):
            self.__items[i] = self.__items[i-1]
        #添加元素
        self.__items[index] = item
        self.__size += 1
    #删除元素
    def remove(self,index):
        if index < 0 or index >= self.__size:
            raise IndexError(f"索引{index}超出范围")
        #从前往后移
        for i in range(index,self.__size-1):
            self.__items[i] = self.__items[i+1]
        self.__size -= 1
    #删除第一个匹配的元素(按值来删除)
    def remove_value(self,item):
        index = self.find(item)
        if index == -1:
            return False
        self.remove(index)
        return True
    #访问
    def get(self,index):
        if index < 0 or index >= self.__size:
            raise IndexError(f"索引{index}超出范围")
        return self.__items[index]
    #修改
    def set(self,index,value):
        if index < 0 or index >= self.__size:
            raise IndexError(f"索引{index}超出范围")
        self.__items[index] = value