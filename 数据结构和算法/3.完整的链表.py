#链表就像一串手镯，节点就像上面的珠子，需要用链条将其串联起来
#需要两个类，一个用来作节点的类，一个来用作链条的类
#创建节点
class Node:
    def __init__(self,data,next = None):
        #用来保存节点中的数据
        self.data = data
        #用来保存指向下一节点的指针
        self.next = next
#创建链条
class LinkedList:
    def __init__(self):
        #定义链条的初始长度
        self.__size = 0
        #self.__head是一个链表的一个属性(头指针)
        #存一个Node实例,被头指针指向的就是头节点
        self.__head = Node(None)
        #若是没有不带头节点的链表，依然会有头指针
        #但是不带头节点，所以头指针指向的就是首元节点
        #由于空链表什么都没有，所以等于None
        #self.__head = None
    #获取链条的长度
    @property
    def size(self):
        return self.__size
    #判断链表是否为空
    def is_empty(self):
        return self.__size == 0
    #头插法：
    """
    有头节点的思路：
        1.新节点插在头节点之后，首元节点之前，成为新的首元节点
        2.创建一个新节点，新节点的next指向首元节点
        3.让头节点指向新节点
        4.让长度+1
    """
    def insert_has_head(self,data):
        #创建新节点，包含数据和指针
        new_node = Node(data,None)
        #让新节点指向原来的第一个节点
        new_node.next = self.__head.next
        #让头节点指向新节点
        self.__head.next = new_node
    """
    没有头节点的思路：
        1.新节点直街插到最前面，成为新的首元节点
        2.新节点的next指向首元节点(也就是现在的self.__head = None)
        3.让self.__head(头指针)指向新节点
        4.让长度+1   
    """
    # def insert_no_head(self,data):
    #     #创建一个新节点，包括数据和指针
    #     new_node = Node(data,None)
    #     #新节点指向首元节点
    #     new_node.next = self.__head
    #     #更新头指针
    #     self.__head = new_node
    #     self.__size += 1

    #尾插法：
    """
    1.创建新节点
    2.如果链表为空，新节点就是头节点
    3.否则找到当前链表的最后一个节点，
      让最后一个节点的指针指向新节点
    4.长度+1
    """
    def insert_tail(self,data):
        #创建新节点
        new_node = Node(data,None)
        #判断当前链表是否为空
        if self.is_empty():
            #如果链表为空，则新节点就是头节点
            self.__head = new_node
        else:
            #如果链表不为空，则让最后一个节点指向新节点
            #从第一个节点开始
            current = self.__head
            while current.next is not None:
                #查找下一个节点
                current = current.next
            #将最后一个节点的next指向新节点
            current.next = new_node
        #链表长度+1
        self.__size += 1
    #删除元素
    def remove(self,index):
        #判断数据是否合法
        if index < 0 or index >= self.__size:
            raise IndexError("index out of range")
        #如果删除的是头节点
        if index == 0:
            #删除原来的头节点，让头节点指向下一个节点
            self.__head = self.__head.next
        #如果不是头节点
        else:
            #从第一个节点开始
            node = self.__head
            #对链表进行遍历
            for i in range(index-1):
                #获取删除的节点的前一个节点
                node = node.next
            #指向被删除节点的下一个节点
            node.next = node.next.next
        #修改长度-1
        self.__size -= 1
    #获取元素
    def get(self,index):
        if index < 0 or index >= self.__size:
            raise IndexError("index out of range")
        current = self.__head
        for i in range(index):
            current = current.next
        return current.data
    #修改元素
    def set(self,index,item):
        if index < 0 or index >= self.__size:
            raise IndexError("index out of range")
        #从第一个节点开始
        node = self.__head
        #对链表进行遍历
        for i in range(index):
            #获取修改的节点的前一个节点
            node = node.next
        node.data = item
    #查找元素
    def find(self,item):
        #从头节点开始
        current = self.__head
        #对应的下标
        index = 0
        #只要节点不为0
        while current:
            if current.data == item:
                return index
            current = current.next
            index += 1
        return -1
    #插入元素
    def insert(self,index,data):
        #判断索引是否生效
        if index < 0 or index >= self.__size:
            raise IndexError("index out of range")
        if index == 0:
            new_node = Node(data,None)
            #有头节点的情况
            new_node.next = self.__head.next
            self.__head.next = new_node
            #无头节点的情况
            # new_node.next = self.__head
            # self.__head = new_node
        else:
            #从头节点开始
            current = self.__head
            for i in range(index-1):
                current = current.next
            #创建新节点
            new_node = Node(data,None)
            #将遍历到的前一个节点的下一个节点赋给新节点的下一个节点
            new_node.next = current.next
            #再将新节点赋给前一个节点的下一个节点
            current.next = new_node
        self.__size += 1
    #打印链表内通(方便查看结果)
    def print_list(self):
        #判断链表中是否有节点
        if self.is_empty():
            return -1
        #从前往后打印链表所有数据
        #从第一个节点
        current = self.__head
        while current is not None:
            #输出当前节点的数据
            print(current.data,end = " ")
            #将当前节点指向下一个节点
            current = current.next
        return "打印完毕"