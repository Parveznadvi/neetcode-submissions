# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:

        if lists==[]:
            return None
        if len(lists)==1:
            return lists[0]

        while(len(lists)>1):
            mergedLists=[]
            mL=ListNode(-1)
            rL=mL
            for i in range(0,len(lists),2):
                rL=mL
                p1=lists[i] 
                if i+1==len(lists):
                    mergedLists.append(p1)
                    break
                p2=lists[i+1]
                while p1!=None and p2!=None:
                    if p1.val<=p2.val:
                        mL.next=p1
                        p1=p1.next
                        mL=mL.next
                    else:
                        mL.next=p2
                        p2=p2.next                
                        mL=mL.next
                while p1!=None:
                    mL.next=p1
                    p1=p1.next
                    mL=mL.next
                while p2!=None:
                    mL.next=p2
                    p2=p2.next
                    mL=mL.next
                mergedLists.append(rL.next)
                mL=ListNode(-1)
            lists=mergedLists
        
        return lists[0]