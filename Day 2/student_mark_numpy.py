import numpy as np
students=['arun','ak','akash','varun','ramya','bala','riya','bob','kummar']
mark=np.array([67,89,90,45,78,89,34,56,20])
average=np.mean(mark)
highest_mark=max(mark)
lowest_mark=min(mark)
print('average',average)
print('highest mark',highest_mark)
print('lowest mark',lowest_mark)

passed=mark[mark>=60]
failed=mark[mark<60]
print('passed_students',passed)
print('count of pass student',passed.size)
print('failed_students',failed)
print('count of failed students',failed.size)
grades=np.where(mark>=90 ,'A',
                np.where (mark>=80,'B',
                          np.where(mark>=70,'C',
                                   np.where(mark>=60,'D',
                                            'fail'
                                            )
                                    )
                            )
                )
print('grades',grades)
result=np.column_stack((students,mark,grades))
print(result)