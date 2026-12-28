class UserRecord:
    def __init__(self, authorName):
        self.authorName = authorName
        #브랜치명 & 해당 브랜치가 가리키는 노드
        self.branchDictionary = {"main": None}
        #현재 있는 브랜치의 이름
        self.head = "main"
        self.commitList:list[CommitNode] = []
        
        
class CommitNode:
    def __init__(self, hash, authorName,message, timestamp):
        self.hash = hash
        self.authorName = authorName
        self.message = message
        self.timestamp = timestamp
        self.parentNodeList:list[CommitNode]=[]



userRecordList:list[UserRecord]=[]
currentUserRecord:UserRecord=None


import datetime
import hashlib
def CalulateHashValue(authorName, message, timestamp):
    #문자열을 연결하고 해시 함수를 적용
    data = f"{authorName}{message}{timestamp}"
    #hash_value = hashlib.blake2b(data, digest_size=3).hexdigest()
    hash_value = hashlib.blake2b(data.encode('utf-8'), digest_size=3).hexdigest()

    return hash_value


def InitializeAuthorRecord(authorName):
    global currentUserRecord
    #
    currentUserRecord=None


    #기존에 동일 저자의 데이터가 있는지 탐색;
    for record in userRecordList:
        if record.authorName == authorName:
            currentUserRecord = record
            break



    #selectedCommitNode=None
    #동일 저자의 데이터가 있으면;
    if currentUserRecord is not None:
        #나중에; 헤드=>브랜치=>마지막 노드 찾아서 사용;
        pass

    #동일 저자 없으면;
    else:
        #새 저자 레코드(저자명)만들어서; 초기화할때 헤드=메인, 브랜치{메인:논} 설정됨;
        newAuthorRecord =UserRecord(authorName)
        #저자 레코드 리스트에 새 레코드 추가;
        userRecordList.append(newAuthorRecord)

        #선택된 저자 레코드=할당;
        currentUserRecord=newAuthorRecord



    print("Initialized repository.")
    print(f"Current Branch : {currentUserRecord.head}")
    print(f"Current User : {currentUserRecord.authorName}")


def GenerateNewBranch(branchName):
    global currentUserRecord

    
    if currentUserRecord == None:
        print("initialize author")
        return
    
    if branchName in currentUserRecord.branchDictionary:
        print("이미 존재하는 브랜치입니다.")
        return

    #새 브랜치가 가리키는 위치= 기존 브랜치가 가리키던 위치;
    currentUserRecord.branchDictionary[branchName] = currentUserRecord.branchDictionary[currentUserRecord.head]

    #선택된 레코드.브랜치[]에 새 브랜치 추가;
    print(f"Created branch : {branchName}")


def SwitchBranch(branchName):
    global currentUserRecord

    #없으면; 경고 출력;
    if branchName not in currentUserRecord.branchDictionary:
        print(branchName+" does not exist.")
        return

    #HEAD = 대상_브랜치명으로 값만 변경
    currentUserRecord.head = branchName
    print(f"Switched to branch : {branchName}")






#커밋(메세지);
def GenerateNewCommit(commitMsg):
    global currentUserRecord


    #저자 확인
    if currentUserRecord is None:
        print("저자명을 먼저 설정해야 합니다.")
        return
        
    #부모 노드 찾기
    parent_commit = currentUserRecord.branchDictionary[currentUserRecord.head]
    #새 커밋 생성
    timeStamp=datetime.datetime.now().time()
    hashValue=CalulateHashValue(currentUserRecord.authorName,commitMsg,timeStamp)
    newCommitNode=CommitNode(hashValue,currentUserRecord.authorName,commitMsg,timeStamp)
    newCommitNode.parentNodeList.append(parent_commit)
    #
    hash_NodeDictianary[newCommitNode.hash]=newCommitNode
    #포인터 갱신
    currentUserRecord.branchDictionary[currentUserRecord.head] = newCommitNode
    #노드 리스트에 추가
    currentUserRecord.commitList.append(newCommitNode)


    #키워드 역색인 테이블에 키,값 추가;
    AllocateNewDataToKeywordTable(commitMsg,newCommitNode)
    #저자 역색인 테이블에 키,값 추가;
    AllocateNewDataToAuthorTable(currentUserRecord.authorName,newCommitNode)


    #선택된 커밋=새 노드;
    print(f"[{currentUserRecord.head} {newCommitNode.hash}] {newCommitNode.message}")




keywordTable={}
authorTable={}
def AllocateNewDataToKeywordTable(commitMsg,commitNode):
    #키워드[]=커밋 메세지를 ' '로 스플릿, lower();
    keywordList=commitMsg.lower().split(" ")
    #for 키워드[]
    for keyword in keywordList:
        #기존 딕셔너리에 키가 존재하면 
        if keyword in keywordTable:
            #해당 키의 값[]에 커밋의 해시값 추가;
            keywordTable[keyword].append(commitNode)
        #존재하지 않으면;
        else:
            #새 키로 넣고, 값[]에 커밋의 해시값 추가;
            keywordTable[keyword]=[commitNode]


def AllocateNewDataToAuthorTable(authorName,commitNode):
    #저자명이 기존 딕셔너리에 키로 존재하면
    if authorName in authorTable:
        #해당 키의 값[]에 커밋의 해시값 추가;
        authorTable[authorName].append(commitNode)
    #존재하지 않으면;
    else:
        #새 키로 넣고, 값[]에 커밋의 해시값 추가;
        authorTable[authorName]=[commitNode]





def SearchCommitWithKeyword(keyword):
    #인풋값을 키로 키워드 테이블에서 값[]들 출력;
    #테이블에 키가 있으면;
    if keyword in keywordTable:
        commitList=keywordTable.get(keyword)
        print(f"Found {str(len(commitList))} commit:")
        #
        for commitNode in commitList:
            #print(f"commit {commitNode.hash} ({commitNode.authorName} {commitNode.timeStamp})[{commitNode.branchName}]")
            #print(f"commit {commitNode.hash} ({commitNode.authorName} {commitNode.timeStamp})[{commitNode.branchName}]")
            #- 해시값 : 커밋 메세지
            print(f"- {commitNode.hash} : {commitNode.message}")
    #키가 없으면;
    else:
        print(f"No commits contains {keyword}.")
        

def SearchCommitWithAuthorName(authorName):
    #인풋값을 키로 키워드 테이블에서 값[]들 출력;
    #테이블에 키가 있으면;
    if authorName in authorTable:
        commitList=authorTable.get(authorName)
        print(f"Found {str(len(commitList))} commit:")
        #
        for commitNode in commitList:
            #print(f"commit {commitNode.hash} ({commitNode.authorName} {commitNode.timeStamp})[{commitNode.branchName}]")
            print(f"- {commitNode.hash} : {commitNode.message}")

    #키가 없으면;
    else:
        print(f"No commits made by {authorName}.")




def GenerateNodeHash_BranchDictionary(userRecord:UserRecord):
    nodeHash_BranchDictionary = {}

    for branch_name, latest_commit in userRecord.branchDictionary.items():
        currentNode:CommitNode = latest_commit
        while currentNode is not None:
            if currentNode.hash not in nodeHash_BranchDictionary:
                nodeHash_BranchDictionary[currentNode.hash] = branch_name
            
            # 부모가 여러 개(병합 커밋)라도 '첫 번째 부모(본래 브랜치 줄기)'만 추적
            currentNode = currentNode.parentNodeList[0] if currentNode.parentNodeList else None

    return nodeHash_BranchDictionary


def PrintLog():
    count:int=0
    
    ##for레코드[]
    #for i in range(len(userRecordList)):
    #    record_i:UserRecord = userRecordList[i]
        
    #    hashBranchDict_i=GenerateNodeHash_BranchDictionary(record_i)
        
    #    #리스트[] 내용 역순으로 출력;
    #    for node_j in reversed(record_i.commitList):
    #        #print(f"commit {node_j.hash} ({node_j.authorName}, {node_j.timestamp}) [{node_j.branchName}]")
    #        branchName_j=hashBranchDict_i.get(node_j.hash, "unknown")
    #        print(f"commit {node_j.hash} ({node_j.authorName}, {node_j.timestamp}) [{branchName_j}]")
    #        print(f"{node_j.message}")
    #        count+=1
    
    
    #그래프 탐색 로직 사용하게;
    for i in range(len(userRecordList)):
        userRecord_i:UserRecord=userRecordList[i]
        #빈 리스트 선언
        totalParentNodeList_i:list[CommitNode]=[]
        hashBranchDict_i=GenerateNodeHash_BranchDictionary(userRecord_i)

        #print(f"brachDict : {userRecord_i.branchDictionary}")
        #브랜치[]
        #for j in range(len(userRecord_i.branchDictionary)):
        for node_j in userRecord_i.branchDictionary.values():
            #node_j:CommitNode=userRecord_i.branchDictionary[j]
            #print(f"node_j : {node_j.hash}")
            if node_j is None:
                continue
            
            #브랜치의 최신 커밋에서 부모 노드 리스트 생성;
            parentList_j=GenerateParentNodeList(node_j)
            #print(f"parentList : {parentList_j}")
            #부모 리스트i를 뒤집어서; 
            for parentNode in parentList_j[::-1]:
                #print(f"parentNode : {parentNode.hash}")
                #통합 리스트에 없으면 추가;
                if parentNode not in totalParentNodeList_i:
                    totalParentNodeList_i.append(parentNode)

        #
        for j in range(len(totalParentNodeList_i)):
            parentNode_j:CommitNode=totalParentNodeList_i[j]
            #print(f"commit {node_j.hash} ({node_j.authorName}, {node_j.timestamp}) [{node_j.branchName}]")
            branchName_j=hashBranchDict_i.get(parentNode_j.hash, "unknown")
            print(f"commit {parentNode_j.hash} ({parentNode_j.authorName}, {parentNode_j.timestamp}) [{branchName_j}]")
            print(f"{parentNode_j.message}")
            count+=1


    if count == 0:
        print("로그 없음.")


#그래프 탐색 로직 사용
def PrintLogSortedByAuthor():
    count:int=0
    
    #그래프 탐색 로직 사용하게;
    for i in range(len(userRecordList)):
        userRecord_i:UserRecord=userRecordList[i]
        #빈 리스트 선언
        totalParentNodeList_i:list[CommitNode]=[]
        hashBranchDict_i=GenerateNodeHash_BranchDictionary(userRecord_i)

        #브랜치[]
        for node_j in userRecord_i.branchDictionary.values():
            if node_j is None:
                continue
            
            #브랜치의 최신 커밋에서 부모 노드 리스트 생성;
            parentList_j=GenerateParentNodeList(node_j)
            #부모 리스트i를 뒤집어서; 
            for parentNode in parentList_j[::-1]:
                #통합 리스트에 없으면 추가;
                if parentNode not in totalParentNodeList_i:
                    totalParentNodeList_i.append(parentNode)


        #저자명 먼저 출력후
        print(f"[Author : {userRecord_i.authorName}]")
        #
        for j in range(len(totalParentNodeList_i)):
            parentNode_j:CommitNode=totalParentNodeList_i[j]
            branchName_j=hashBranchDict_i.get(parentNode_j.hash, "unknown")
            print(f"commit {parentNode_j.hash} ({parentNode_j.timestamp}) [{branchName_j}]")
            print(f"{parentNode_j.message}")
            count+=1


    if count == 0:
        print("로그 없음.")

#def PrintLogSortedByAuthor():
#    count=0
#    #for 저자 레코드 리스트
#    for i in range(len(userRecordList)):
#        record_i:UserRecord = userRecordList[i]
        
#        hashBranchDict_i=GenerateNodeHash_BranchDictionary(record_i)

#        #저자명 먼저 출력후
#        print(f"[Author : {record_i.authorName}]")
        
#        #리스트[] 내용 역순으로 출력;
#        for node_j in reversed(record_i.commitList):
#            #리스트 전부 출력; 저자명 빼고;
#            branchName_j=hashBranchDict_i.get(node_j.hash, "unknown")
#            print(f"commit {node_j.hash} ({node_j.timestamp}) [{branchName_j}]")
#            print(f"{node_j.message}")
#            count+=1

#    if count == 0:
#        print("로그 없음.")


def PrintLogSortedByDate():
    count=0
    #날짜순 리스트 선언;
    sortedList:list[CommitNode]=[]
    
    #for레코드[]
    for i in range(len(userRecordList)):
        record_i:UserRecord = userRecordList[i]
        
        #자식 노드 리스트[]를;
        for node_j in record_i.commitList:
            #날짜순 리스트에 날짜순으로 삽입/추가;
            AddOrInsertNodeToSortedListByDate(sortedList,node_j)
            #print(f"sortedList {j} : {sortedList}")

    #날짜순 리스트 내용대로 출력;
    for i in range(len(sortedList)):
        node_i:CommitNode=sortedList[i]
        #print(f"commit {node_i.hash} ({node_i.authorName}, {node_i.timestamp}) [{node_i.branchName}]")
        print(f"commit {node_i.hash} ({node_i.authorName}, {node_i.timestamp})")
        print(f"{node_i.message}")
        count+=1

    if count == 0:
        print("로그 없음.")



#조상 커밋 출력();
def PrintAncestorNodes(startingNode):
    #부모 방향 리스트 생성(해당 커밋) 호출;
    parentNodeList:list[CommitNode]=GenerateParentNodeList(startingNode)
    
    if len(parentNodeList) <= 1:
        print("부모 노드가 존재하지 않음.")
        return
    #리스트[1부터] 내용 차례로 출력;
    for i in range(len(parentNodeList)):
        if i >= 1:
            node_i:CommitNode =parentNodeList[i]
            #commit 해시값 (저자명, 날짜) [브랜치명] 커밋메세지
            print(f"commit {node_i.hash} ({node_i.authorName} {node_i.timestamp})")# [{node_i.branchName}]")
            print(f"{node_i.message}")



#기존에 내가 짠 함수
'''
def FindPathBetweenNode1AndNode2(node1:CommitNode, node2:CommitNode):
    shortestPathList:list[CommitNode]=[]

    #1.커밋1에서 부모 타고 올라가다 커밋2 만나는 경우; 타고 올라가던 부모 노드 리스트 순서대로 출력;
    #노드1의 부모경로 딕셔너리 생성();
    parentPathDictionary1:dict[CommitNode,list[CommitNode]]=GeneratePathsToAncestorsWithBFS(node1)
    #딕셔너리1 >0이면;
    #if len(parentPathDictionary1)>0:
    if parentPathDictionary1:
        keyList:list[CommitNode]=list(parentPathDictionary1)

        #for 딕셔너리;
        for i in range(len(parentPathDictionary1)):
            #딕셔너리 키값이 노드2일때;
            if keyList[i] == node2:
                #최단 경로리스트가 빈 경우; 바로 할당;
                if len(shortestPathList)==0:
                    shortestPathList=parentPathDictionary1[keyList[i]]
                #최단경로 리스트가 있고, 
                else:
                    #경로 길이가 기존 최단경로 길이보다 짧으면;
                    if len(parentPathDictionary1[keyList[i]]) < len(shortestPathList):
                        #최단 경로 리스트에 할당;
                        shortestPathList=parentPathDictionary1[keyList[i]]

        #최단 경로 리스트>0이면;
        #if len(shortestPathList)>0:
        if shortestPathList:
            #해당 경로를 반환;
            return shortestPathList



    #2.커밋2에서 부모타고 올라가다 커밋1 만나는 경우; 타고 올라가던 부모 노드 리스트 역순으로 출력;
    #노드2의 부모경로 딕셔너리 생성();
    parentPathDictionary2:dict[CommitNode,list[CommitNode]]=GeneratePathsToAncestorsWithBFS(node2)
    #딕셔너리2>0이면;
    #if len(parentPathDictionary2)>0:
    if parentPathDictionary2:
        keyList:list[CommitNode]=list(parentPathDictionary2)

        #for 딕셔너리2;
        for i in range(len(parentPathDictionary2)):
            #딕셔너리 키값이 노드1일때;
            if keyList[i] == node1:
                #최단 경로리스트가 빈 경우; 바로 할당;
                if len(shortestPathList)==0:
                    shortestPathList=parentPathDictionary2[keyList[i]]
                #최단경로 리스트가 있고, 
                else:
                    #경로 길이가 기존 최단경로 길이보다 짧으면;
                    if len(parentPathDictionary2[keyList[i]]) < len(shortestPathList):
                        #최단 경로 리스트에 할당;
                        shortestPathList=parentPathDictionary2[keyList[i]]

        #최단 경로 리스트>0이면;
        #if len(shortestPathList)>0:
        if shortestPathList:
            #해당 경로를 뒤집어서 반환;
            return shortestPathList.reverse()




    #3.노드1과 노드2의 공통 부모가 존재하는 경우;
    #노드1의 부모경로 딕셔너리1 생성;
    #노드2의 부모경로 딕셔너리2 생성;
    #shortestPathList=[]
    #for 딕셔너리1
    for i in range(len(parentPathDictionary1)):
        keyList1:list[CommitNode]=list(parentPathDictionary1)

        #for 딕셔너리2;
        for j in range(len(parentPathDictionary2)):
            keyList2:list[CommitNode]=list(parentPathDictionary2)

            #경로1[i]의 키값과 경로2[j]의 키값이 일치하면;
            if keyList1[i]==keyList2[j]:
                #합친 경로=경로1[i]의 경로 + 뒤집은 경로2[j]
                integratedPathList=parentPathDictionary1[keyList1[i]]+parentPathDictionary2[keyList2[j]].reverse()
                #최단 경로 리스트==[]이면
                #if len(shortestPathList)==0:
                if not shortestPathList:
                    #합친 경로를 최단 경로[]에 할당;
                    shortestPathList=integratedPathList
                #!=[]면;
                    #합친 경로의 길이가; 최단 경로[] 길이보다 작으면 할당;
                    if len(integratedPathList) < len(shortestPathList):
                        shortestPathList=integratedPathList
                    
                    
    #최단경로[] !=[]이면; 
    #if len(shortestPathList)>0:
        #최단경로[] 반환;
    return shortestPathList


    #4.끝까지 없으면;
    #[]이면; 최단 경로 없음 출력;
'''

#내가 짠 함수의 문제점들을 수정한 함수
'''
def FindPathBetweenNode1AndNode2(node1: CommitNode, node2: CommitNode) -> list[CommitNode]:
    shortestPathList: list[CommitNode] = []

    parentPathDictionary1: dict[CommitNode, list[CommitNode]] = GeneratePathsToAncestorsWithBFS(node1)
    parentPathDictionary2: dict[CommitNode, list[CommitNode]] = GeneratePathsToAncestorsWithBFS(node2)

    # 1. 커밋1에서 부모 타고 올라가다 커밋2 만나는 경우 (node1 -> ... -> node2)
    if node2 in parentPathDictionary1:
        path1 = parentPathDictionary1[node2]
        if not shortestPathList or len(path1) < len(shortestPathList):
            shortestPathList = path1

    # 2. 커밋2에서 부모 타고 올라가다 커밋1 만나는 경우 (node1 -> ... -> node2 순서로 뒤집음)
    if node1 in parentPathDictionary2:
        path2 = list(reversed(parentPathDictionary2[node1]))
        if not shortestPathList or len(path2) < len(shortestPathList):
            shortestPathList = path2

    # 3. 공통 조상을 거쳐서 만나는 경우 (node1 -> ... -> 공통조상 -> ... -> node2)
    for ancestor in parentPathDictionary1:
        if ancestor in parentPathDictionary2:
            # ancestor가 중복으로 들어가지 않게 path2의 마지막(ancestor)은 제외하고 역순으로 연결
            path_to_ancestor = parentPathDictionary1[ancestor]
            path_from_ancestor = list(reversed(parentPathDictionary2[ancestor][:-1]))
            combined_path = path_to_ancestor + path_from_ancestor

            if not shortestPathList or len(combined_path) < len(shortestPathList):
                shortestPathList = combined_path

    # 1, 2, 3 모두 해당 없으면 빈 리스트([])가 반환되어 TypeError를 방지함
    return shortestPathList

'''

#코드를 최적화한 함수
def FindPathBetweenNode1AndNode2(node1: CommitNode, node2: CommitNode) -> list[CommitNode]:
    if node1 is None or node2 is None:
        return []

    paths1 = GeneratePathsToAncestorsWithBFS(node1)  # node1 -> 조상들 경로
    paths2 = GeneratePathsToAncestorsWithBFS(node2)  # node2 -> 조상들 경로

    # 공통으로 도달 가능한 모든 노드(공통 조상 후보, 직계 포함) 찾기
    common_ancestors = set(paths1.keys()) & set(paths2.keys())
    if not common_ancestors:
        return []

    shortest_path = []
    for ancestor in common_ancestors:
        # paths1[ancestor]: [node1, ..., ancestor]
        # paths2[ancestor]: [node2, ..., ancestor] -> 뒤집어서 ancestor 제외 후 이어붙임
        full_path = paths1[ancestor] + list(reversed(paths2[ancestor][:-1]))
        
        if not shortest_path or len(full_path) < len(shortest_path):
            shortest_path = full_path

    return shortest_path







#날짜순 리스트에 날짜순으로 삽입/추가();
def AddOrInsertNodeToSortedListByDate(sortedList:list[CommitNode], inputNode:CommitNode):
    
    #정렬된 리스트 안에 이미 있으면;
    if inputNode in sortedList:
        return
    #리스트 길이가 0이면; 
    elif len(sortedList) <= 0:
        #바로 추가
        sortedList.append(inputNode)
    #0>면;
    else:
        isInserted=False
        #리스트 돌면서;
        for i in range(len(sortedList)):
            #리스트[ㅑ].날짜값 < 인풋노드.날짜값이면 
            if sortedList[i].timestamp < inputNode.timestamp:
                #리스트.삽입(ㅑ,인풋노드)
                sortedList.insert(i,inputNode)
                #삽입됨=트루;
                isInserted=True
                break

        #삽입됩==펄스면;
        if isInserted==False:
            #리스트.추가(인풋 노드)
            sortedList.append(inputNode)


from collections import deque
#부모 방향으로 가면서 리스트에 담아서 반환()
def GenerateParentNodeList(currentNode : CommitNode):
    if currentNode is None:
        return

    parentNodeList=[]
    queue = deque([currentNode])
    visited = {currentNode}  # 이미 출력한 조상 중복 방지

    while queue:
        curr:CommitNode = queue.popleft()
        #print(curr.)
        parentNodeList.append(curr)

        # 부모 노드 리스트를 순회하며 큐에 추가
        for parent in curr.parentNodeList:
            if parent is not None and parent not in visited:
                visited.add(parent)
                queue.append(parent)
                #parentNodeList.append(parent)
    
    return parentNodeList





def GeneratePathsToAncestorsWithBFS(startingNode: CommitNode) -> dict[CommitNode, list[CommitNode]]:
    """start_node에서 도달 가능한 모든 조상까지의 최단 경로 딕셔너리 반환"""

    if startingNode is None:
        return {}
    
    node_pathDictionary = {startingNode: [startingNode]}
    nodeQueue = deque([startingNode])

    while nodeQueue:
        currentNode:CommitNode = nodeQueue.popleft()
        
        if currentNode is None:
            continue

        for parent in currentNode.parentNodeList:
            #부모노드를 목적지로하는 경로가 딕셔너리에 존재하지 않는 경우;
            if parent is not None and parent not in node_pathDictionary:
                #딕셔너리에; 새 목적지를 키값으로, 기존 경로+새 목적지를 경로값으로 하는 정보를 추가
                node_pathDictionary[parent] = node_pathDictionary[currentNode] + [parent]
                #
                nodeQueue.append(parent)
    return node_pathDictionary



#해시값으로 노드찾기()
#def FindNodeWithHashValue(hash):
#    #nodeToReturn=None
#    #레코드[]
#    for i in range(len(userRecordList)):
#        record_i:UserRecord=userRecordList[i]
        
#        #노드[]
#        for j in range(len(record_i.commitList)):
#            node_j:CommitNode=record_i.commitList[j]
#            #찾는 해시값과 일치하면; 반환
#            if node_j.hash == hash:
#                return node_j
    
#    return None

hash_NodeDictianary:dict[str, CommitNode] = {}




###########
def initUsername(args):
    InitializeAuthorRecord(args.userName)
    
def branchBranchname(args):
    GenerateNewBranch(args.branchName)
    
def switchBranchname(args):
    SwitchBranch(args.branchName)
    
def commitMessage(args):
    GenerateNewCommit(args.message)
    
#def log(args):
#    PrintLog()
def handle_log(args):
    if args.sort_by == "date":
        #print("날짜(date) 기준으로 정렬된 로그를 출력합니다.")
        PrintLogSortedByDate()
    elif args.sort_by == "author":
        #print("작성자(author) 기준으로 정렬된 로그를 출력합니다.")
        PrintLogSortedByAuthor()
    else:
        # args.sort_by가 None일 때 실행됨
        #print("정렬 없이 전체 로그 내용을 출력합니다.")
        PrintLog()
#def logSortbyDate(args):
#    PrintLogSortedByDate()
    
#def logSortbyAuthor(args):
#    PrintLogSortedByAuthor()

def pathCommit1Commit2(args):
    #node1=해시값으로 노드찾기(args.commit1)
    node1=hash_NodeDictianary.get(args.commitHash1)#FindNodeWithHashValue(args.commit1)
    #node2=해시값으로 노드찾기(args.commit2)
    node2=hash_NodeDictianary.get(args.commitHash2)#FindNodeWithHashValue(args.commit2)
    
    if node1 is None:
        print(f"해시값 {args.commit1}인 노드가 존재하지 않습니다.")
    elif node2 is None:
        print(f"해시값 {args.commit2}인 노드가 존재하지 않습니다.")

    else:
        shortestPathNodeList:list[CommitNode]=FindPathBetweenNode1AndNode2(node1, node2)
        #if len(shortestPathNodeList) == 0:
        if not shortestPathNodeList:
            print("경로가 없습니다.")
        else:
            string:str="Path "+("->".join(node.hash for node in shortestPathNodeList))
            print(string)

    
def ancestorsCommithash(args):
    #입력받은 커밋의 해시값으로 노드 찾기;
    node=hash_NodeDictianary.get(args.commitHash)#FindNodeWithHashValue(args.commitHash)
    
    if node is None:
        print("입력한 해시값의 노드가 존재하지 않습니다.")
    else:
        #찾은 노드값에서부터 부모찾는 함수 호출;
        PrintAncestorNodes(node)
    
#def searchKeyword(args):
#    SearchCommitWithKeyword(args.keyword)
    
#def searchAuthorname(args):
#    SearchCommitWithAuthorName(args.authorName)
def handle_search(args):
    if args.author:
        #print(f"작성자 '{args.author}'의 글을 검색합니다.")
        SearchCommitWithAuthorName(args.author)
    elif args.keyword:
        #print(f"키워드 '{args.keyword}'로 검색합니다.")
        SearchCommitWithKeyword(args.keyword)
    else:
        print("에러: 검색할 <keyword> 또는 --author=<name> 중 하나를 입력하세요.")




import argparse
import shlex
#메인파서,서브파서 생성
parser=argparse.ArgumentParser(description="")
subparser=parser.add_subparsers(dest="command", required=True)

#명령어 등록 및 전용 인자 설정
parser_initUsername=subparser.add_parser("INIT")
parser_initUsername.add_argument("userName", type=str)
parser_initUsername.set_defaults(func=initUsername)
#
parser_branchBranchname=subparser.add_parser("BRANCH")
parser_branchBranchname.add_argument("branchName", type=str)
parser_branchBranchname.set_defaults(func=branchBranchname)
#
parser_switchBranchname=subparser.add_parser("SWITCH")
parser_switchBranchname.add_argument("branchName", type=str)
parser_switchBranchname.set_defaults(func=switchBranchname)
#
parser_commitMessage=subparser.add_parser("COMMIT")
parser_commitMessage.add_argument("message", type=str)
parser_commitMessage.set_defaults(func=commitMessage)
#
parser_log=subparser.add_parser("LOG")
parser_log.add_argument(
    "--sort-by",
    choices=["date", "author"],
    default=None,  # 생략해도 동일하게 None이 들어감
    help="정렬 기준 선택 (미입력 시 전체 출력)"
)
parser_log.set_defaults(func=handle_log)
#parser_log.set_defaults(func=log)
#
parser_pathCommit1Commit2=subparser.add_parser("PATH")
parser_pathCommit1Commit2.add_argument("commitHash1", type=str)
parser_pathCommit1Commit2.add_argument("commitHash2", type=str)
parser_pathCommit1Commit2.set_defaults(func=pathCommit1Commit2)
#
parser_ancestorsCommithash=subparser.add_parser("ANCESTORS")
parser_ancestorsCommithash.add_argument("commitHash", type=str)
parser_ancestorsCommithash.set_defaults(func=ancestorsCommithash)
#
parser_search=subparser.add_parser("SEARCH")
#parser_searchKeyword.add_argument("keyword", type=str)
#parser_searchKeyword.set_defaults(func=searchKeyword)
# 둘 중 하나만 반드시 선택하도록 강제 (동시 입력 및 둘 다 미입력 시 자동 에러)
group = parser_search.add_mutually_exclusive_group(required=True)
group.add_argument("keyword", nargs="?", default=None, help="검색할 키워드")
group.add_argument("--author", default=None, help="작성자 이름")
parser_search.set_defaults(func=handle_search)




#
#parser_logSortbyDate=subparser.add_parser("")
#parser_logSortbyDate.add_argument("date", type=)
#parser_logSortbyDate.set_defaults(func=logSortbyDate)
##
#parser_logSortbyAuthor=subparser.add_parser("")
#parser_logSortbyAuthor.add_argument("authorName", type=str)
#parser_logSortbyAuthor.set_defaults(func=logSortbyAuthor)

#
#parser_searchAuthorname=subparser.add_parser("")
#parser_searchAuthorname.add_argument("authorName", type=str)
#parser_searchAuthorname.set_defaults(func=searchAuthorname)




import sys

while True:
    #if userInput.lower() in 
    try:
        print("")
        userInput=input("mini-git> ").strip()
        if not userInput:
            continue
        else:
            tokens=shlex.split(userInput)
            args=parser.parse_args(tokens)
            args.func(args)
    except SystemExit:
        pass
    except ValueError as e:
        print(f"입력 형식 오류 : {e}")
    except KeyboardInterrupt:
        print("\n프로그램을 안전하게 종료합니다.")
        sys.exit(0)
        #break
