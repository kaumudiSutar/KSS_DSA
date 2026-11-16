class listnode:
    def __init__(self,val=0,next=None):
        self.val=val
        self.next=next
def MergeTwoLists(list1,list2):
    dummy=listnode(-1)
    current=dummy
    while list1 and list2:
        if list1.val<list2.val:
            current.next=list1
            list1=list1.next
        else:
            current.next=list2
            list2 = list2.next
        current=current.next
    current.next= list1 or list2
    return dummy.next
list1 = listnode(1,listnode(7,listnode(5)))
list2 = listnode(2,listnode(4,listnode(6)))
result = MergeTwoLists(list1,list2)
while result:
    print (result.val,end="")
    result = result.next

