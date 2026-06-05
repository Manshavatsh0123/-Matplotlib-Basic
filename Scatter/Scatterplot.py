import matplotlib.pyplot as plt

hours_studies =[1,2,3,4,5,6,7]
exam_score=[50,60,30,50,40,20,70]

plt.scatter(hours_studies,exam_score,color='green',marker='^',label='Student data')

plt.xlabel('Houre studies')
plt.ylabel('Exam Score')
plt.title('Relationship between Student Time and Exam Score')

plt.legend()
plt.grid(True)

plt.show()