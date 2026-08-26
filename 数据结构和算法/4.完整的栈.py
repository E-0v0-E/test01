"""
什么是栈：
    栈是一种后进先出(LIFO,last in First Out)的数据结构
"""

class Stack:
    def __init__(self):
        #初始栈中没有元素
        self.__size = 0
        #使用列表存储数据
        self.__items = []
    #获取栈中的元素个数
    @property
    def size(self):
        return self.__size
    #判断栈是否为空
    def is_empty(self):
        return self.__size == 0
    #入栈操作
    """
    push方法接受接受一个参数
    使用self.__items.append(item)
    self.__size += 1
    """
    def push(self,item):
        self.__items.append(item)
        self.__size += 1
        print(f"{item}入栈成功，当前有{self.__size}个元素")
    #出栈操作
    def pop(self):
        #从栈顶取出元素并移除它，如果队列为空就抛出异常
        if self.is_empty():
            raise Exception("队列为空，不能出队！")
        #1.获取栈顶元素
        data = self.__items[self.__size-1]
        #2.删除栈顶元素
        del self.__items[self.__size-1]
        #3.长度-1
        self.__size -= 1
        #4.返回被删除的数据
        print(f"出栈成功:{data},还有{self.__size}")
        return data
    #查看栈顶元素方法
    def peek(self):
        #只是查看栈顶元素，不做其他元素
        if self.is_empty():
            print("栈当前为空")
        #返回列表当中的最后一个元素
        return self.__items[self.__size-1]
    def __str__(self):
        if self.is_empty():
            print("栈当前为空")
        print("栈底 -> 栈顶：")
        for i in range(self.__size):
            print (f"{self.__items[i]}",end = " ")
        return ""
if __name__ == "__main__":
    stack = Stack()
    #查看栈的大小
    print(stack.size)
    #判断栈是否为空
    print("栈是否为空",stack.is_empty())
    print()
    #压栈
    stack.push(1)
    print(stack.size)
    print(stack)
    #出栈
    stack.pop()
    print(stack.size)
    print(stack)
