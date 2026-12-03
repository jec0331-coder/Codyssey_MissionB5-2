class AuthorRecord:
    def __init__(self, authorName):
        self.authorName = authorName
        self.branchList=[]
class Branch:
    def __init__(self, branchName):
        self.branchName=branchName
        self.parentBranch=None
        self.childBranch=None
        self.nodeList=[]
class CommitNode:
    def __init__(self, hash, authorName, branchName,message, timestamp):
        #self.nodeName = nodeName
        self.hash = hash
        self.authorName = authorName
        self.branchName=branchName
        self.message = message
        self.timestamp = timestamp
        self.parentNodeList = []
        self.childNodeList=[]
        #self.rootNode = None

authorRecordList=[]
#headNode = None
selectedAuthorRecord = None
selectedBranch=None
selectedCommitNode=None


import datetime

def CalulateHash(authorName, message, timestamp):
    #해시 계산 로직 구현
    #예시로 간단한 해시 계산을 위해 문자열을 연결하고 해시 함수를 적용
    data = f"{authorName}{message}{timestamp}"
    hash_value = hash(data)
    return hash_value

#init userName;
def initAuthorRecord(authorName):
    global selectedAuthorRecord
    global selectedBranch
    global selectedCommitNode
    #global headNode


    #기존에 동일 저자의 데이터가 있는지 탐색;
    for record in authorRecordList:
        if record.authorName == authorName:
            selectedAuthorRecord = record
            break




    selectedCommitNode=None
    #동일 저자 존재하면;
    if selectedAuthorRecord is not None:
        #헤드 브랜치=해당 저자 레코드.브랜치[0]
        selectedBranch=selectedAuthorRecord.branchList[0]
        #선택된 저자 레코드=그 레코드;
        #sel

        if len(selectedAuthorRecord.branchList[0].nodeList) > 0:
            selectedCommitNode = selectedAuthorRecord.branchList[0].nodeList[0]
            while selectedCommitNode.childNode is not None:
                selectedCommitNode = selectedCommitNode.childNode
            #headNode = currentNode


    #동일 저자 없으면;
    else:
        #새 저자 레코드(저자명)만들어서
        newAuthorRecord =AuthorRecord(authorName)
        #저자 레코드 리스트에 새 레코드 추가;
        authorRecordList.append(newAuthorRecord)

        #브랜치(메인)추가;=>init()으로?
        #메인 브랜치 생성, 헤드 설정
        mainBranch=Branch("main")
        #mainNode = commitNode("main", ,authorName, "Initial commit", datetime.now())
        #선택된 저자 레코드=할당;
        selectedAuthorRecord=newAuthorRecord
        #선택된 레코드.브랜치[]에 새 브랜치 추가;
        newAuthorRecord.branchList.append(mainBranch)
        #선택된 브랜치=메인 브랜치;
        selectedBranch=mainBranch
        #선택된 노드=논;
        selectedCommitNode=None




def GenerateNewBranch(branchName):
    global selectedAuthorRecord
    global selectedBranch
    global selectedCommitNode
    
    if selectedAuthorRecord == None:
        print("initialize author")
        return
    
    
    #입력받은 이름으로 새 브랜치 생성;
    newBranch=Branch(branchName)
    #새 브랜치.부모 브랜치=기존 선택된 브랜치;
    newBranch.parentBranch=selectedBranch
    #기존 선택된 브랜치.자식 브랜치=새 브랜치
    selectedBranch.childBranch=newBranch
    #선택된 레코드.브랜치[]에 새 브랜치 추가;
    selectedAuthorRecord.branchList.append(newBranch)



def SwitchBranch(branchName):
    global selectedAuthorRecord
    global selectedBranch
    global selectedCommitNode
    
    branchToSearch=None
    #셀렉티드 레코드.브랜치[]에서 입력받은 이름이 일치하는 브랜치 찾기;
    for branch_i in range(selectedAuthorRecord.branchList):
        if branch_i.branchName==branchName:
            branchToSearch=branch_i
    
    #있으면;#선택된 브랜치=해당 브랜치;
    if branchToSearch is not None:
        selectedBranch=branchToSearch
        selectedCommitNode=None
        #
        if len(selectedBranch.nodeList) > 0:
            selectedCommitNode = selectedBranch.nodeList[0]
            while len(selectedCommitNode.childNodeList) > 0:
                selectedCommitNode = selectedCommitNode.childNodeList[0]

    #없으면; 경고 출력;
    else:
        print(branchName+" does not exist.")



#커밋(메세지);
def GenerateNewCommit(commitMsg):
    global selectedAuthorRecord
    global selectedBranch
    global selectedCommitNode

    
    
    #새 커밋 생성
    timeStamp=datetime.time()
    hashValue=CalulateHash(selectedAuthorRecord.authorName,commitMsg,timeStamp)
    newCommitNode=CommitNode(hashValue,selectedAuthorRecord.authorName,selectedBranch.branchName,commitMsg,timeStamp)

    #기존 선택된 커밋노드 있으면;
    if selectedCommitNode is not None:
        #선택된 노드.자식=새 커밋
        selectedCommitNode.childNodeList.append(newCommitNode)
        #새 커밋.부모=선택된 노드
        newCommitNode.parentNodeList.append(selectedCommitNode)
    
    #선택된 브랜치.커밋[]에 새 커밋 추가
    selectedBranch.nodeList.append(newCommitNode)
    #선택된 커밋=새 노드;
    selectedCommitNode=newCommitNode

    #키워드 역색인 테이블에 키,값 추가;
    AllocateNewDataToKeywordTable(commitMsg,newCommitNode)
    #저자 역색인 테이블에 키,값 추가;
    AllocateNewDataToAuthorTable(selectedAuthorRecord.authorName,newCommitNode)



keywordTable={}
authorTable={}
def AllocateNewDataToKeywordTable(commitMsg,commitNode):
    #키워드[]=커밋 메세지를 ' '로 스플릿, lower();
    keywordList=commitMsg.lower.split(" ")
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

def PrintAncestors():
    global selectedCommitNode
    
    #선택된 커밋에서 부모 타고 올라가면서 커밋들 전부 출력;
    while len(selectedCommitNode.parentNodeList) > 0:
        #commit+ 해시,(저자명,시간) [브랜치명]
        print("commit {selectedCommitNode.hash} ({selectedCommitNode.authorName} {selectedCommitNode.timeStamp})[{selectedCommitNode.branchName}]")
        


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



for레코드[]
for브랜치[]
for커밋[]
커밋정보 출력;
