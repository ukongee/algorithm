import math    
    #순서대로 배포해야됨
    #기능이 다되면 큐에 쌓기
    #하루에 한 번 배포

    
def solution(progresses, speeds):
    answer=[]
    #progresses는 현재진도 +speeds속도
    #걸리는 날짜: (100-progresses) / speeds 나머지 0 아니면 +1해주기 
    
    #순회하면서 걸리는날짜 세주기
    #[5,10,1,1,20,1] -> 5일에 하나 배포, 10일에 3개배포, 20일에 두개
    r_day =[]

    for i in range(len(progresses)):
        day = math.ceil((100-progresses[i]) / speeds[i])
        r_day.append(day)
        
    i=0
    while i < len(r_day):
        count=1
        j = i + 1
        
        while j < len(r_day) and r_day[j] <= r_day[i]:
            count += 1
            j += 1
        answer.append(count)           # 배포
        i = j                          # 나보다 큰 애가 다음 기준

        
        
    
    #다음꺼보다 앞에께 더 크면 나보다 큰거 나타날때까지 +1해준다
    
    #다음꺼랑 비교해서 이전께 작으면 배포

    return answer