import random
import pandas as pd
import matplotlib.pyplot as plt

students = []

for i in range(100):
  Attendance = random.randint(50, 100)
   
  # students_data = { 'id': i+1, 'name': f'student {i+1}', 'Department': 'CSE-CS', 'Attendance': Attendance } not needed

  Maths= { 'Mathematics' : random.randint(0 , 100)
}
  python= { 'Python' :random.randint(0 , 100)
}
  Data_structure_Algorithm= { 'DSA' :random.randint(0 , 100)
}
  Cn= { 'Computer Networks' : random.randint(0 , 100) 
}
  statistics= { 'Statistics' : random.randint(0 , 100)
}

  students_combine_data = {
  'id' : i+1,
  'name' : f'student {i+1}',
  'Department': 'CSE-CS',
   'Attendance': Attendance,
   **Maths,
   **python,
   **Data_structure_Algorithm,
   **Cn,
   **statistics
}

  students.append(students_combine_data)

print(len(students))
print(students[0])
print(students[-1])

# Avg = (
#     Maths['Mathematics'] +
#     python['Python'] +
#     Data_structure_Algorithm['DSA'] +
#     Cn['Computer Networks'] +
#     statistics['Statistics']
# ) / 5 we will use pandas


df = pd.DataFrame(students)
print(df)

# data = df.head(5)
# print(data)

# data  = df.tail(5)
# print(data)

# print(df.shape)
# print(df.columns)

# df.info() #if You print this you would have none value

df.to_csv('data/students_data.csv', index = False)
print(df.head())
print(df.isnull().sum())
print(df.duplicated().sum())
df.info()
print(df.describe())

#creating some null value
df.loc[5 , 'Python' ] = None
df.loc[10 , 'Computer Networks' ] = None
df.loc[15 , 'Attendance' ] = None

#How to handel missing values

avg = df['Python'].mean()
df['Python'] = df['Python'].fillna(avg)
print(df.isnull().sum())

#Fill missing values using the column mean.
df['Attendance'] = df['Attendance'].fillna(
  df['Attendance'].mean()
)
df['Computer Networks'] = df['Computer Networks'].fillna(df['Computer Networks'].mean())

print(df.isnull().sum())
print(df.duplicated().sum())

subjects = [

  'Mathematics',
  'Python',
  'DSA',
  'Computer Networks',
  'Statistics'
]

for col in subjects:
  print(col)
  print('Maximun' , df[col].max())
  print('Minimum' , df[col].min())
  print()

print(df[
    (df['Attendance'] < 0) |
    (df['Attendance'] > 100)
])

for col in subjects:
  invalid = df[(df[col]<0) | (df[col]>100)]
  print(col,"Invalid records" , len(invalid))

  df.to_csv('data/cleaned_students_data.csv' , index = False)

  print("Data Cleaned Successfully!")

  #Calculate each student's average marks
  df['Average'] = df[subjects].mean(axis=1)
  print(df[['id' , 'name','Average']].head(10))

  print('Average:' , df['Average'].mean())

  topper  = df.loc[df['Average'].idxmax()]
  print("Topper Details")
  print(topper)

  #Calculate average marks for every subject
  Students_avg = df[subjects].mean()
  print(Students_avg)

  print("Best Student" , Students_avg.idxmax())
  print("Highest Student" , Students_avg.max())

  print("worst Student" , Students_avg.idxmin())
  print("Lowest Student" , Students_avg.min())

  #Now let's rank all 100 students based on their average marks.

  df['Rank'] = df['Average'].rank(ascending=False , method='min')

  df = df.sort_values(by = 'Average' , ascending=False)

  print(df[['Rank' , 'id' , 'name' , 'Average']].head(10))

  Students_avg.plot(kind = 'bar')

  plt.title('Subject-wise Average Marks')
  plt.xlabel('Subjects')
  plt.ylabel('Average Marks')

  plt.show()

  print("Average Attendance" , df['Attendance'].mean())

  low_Attendance = df[df['Attendance']<75]

  print(df[['id','name','Attendance','Average']])

  print("Total student with low Attendance:" , len(low_Attendance))

  df.loc[df['Attendance'] < 75 ,"Attendance Category"] = 'Low'

  df.loc[df['Attendance'] >= 75 ,"Attendance Category"] = 'High'

  Attendance_analysis = df.groupby('Attendance Category')['Average'].mean()

  print(Attendance_analysis)

  #Attendance vs Academic performance
  plt.scatter(df['Attendance'] , df['Average'])
  plt.title('Attendanc vs Academice performance')
  plt.xlabel('Attendance(%)')
  plt.ylabel('Average Marks')

  plt.show()

  plt.hist(df['Average'] , bins = 10 , edgecolor = 'black')

  plt.title('student Marks Distribution')
  plt.xlabel('Average Marks')
  plt.ylabel('Number of student')

  plt.show()

  top_10 = df.sort_values(by = 'Average' , ascending = False).head(10)

  plt.bar(top_10['name'], top_10['Average'])
  plt.title('Top 10 students')
  plt.xlabel('Student Name')
  plt.ylabel('Average Marks')

  plt.xticks(rotation = 45)
  plt.tight_layout()

  plt.show()

  subjects_avg = df[subjects].mean()

  plt.bar(subjects_avg.index, subjects_avg.values)

  plt.title('Subjects Performance Comparison')
  plt.xlabel('Subjects')
  plt.ylabel('Average Marks')

  plt.xticks(rotation = 45)
  plt.tight_layout()

  plt.show()


  df.to_csv('data/final_students_report.csv', index=False)

print("Final Report Saved Successfully!")

print("Total Students:", len(df))
print("Class Average:", df['Average'].mean())
print("Topper:", df.loc[df['Average'].idxmax(), 'name'])
print("Highest Subject:", subjects_avg.idxmax())
print("Lowest Subject:", subjects_avg.idxmin())

print(df.shape)
print(df.isnull().sum().sum())
print(df.head())