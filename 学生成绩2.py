import numpy as np
import matplotlib.pyplot as plt


# 用随机值初始化学生记录
def initialize_data():
    # 创建一个科目数组
    subject = np.array(['English', 'Maths', 'Science', 'Social', 'History'])
    # 创建一个学生数组
    students = np.array(['Alice', 'Bob', 'Charlie', 'Dan'])
    marks = np.array([[81, 78, 80, 60, 63],
                      [50, 40, 65, 48, 65],
                      [30, 83, 97, 97, 75],
                      [99, 55, 60, 58, 30]])
    return subject, students, marks


# 通过接收用户的输入添加新的学生记录
def add_record(studentArray, subjectArray, marksArray):
    print('\n Add New Student Data\n')
    # 获取学生姓名
    studentName = input('Student Name : ')
    # 初始化与科目长度相同的空分数数组
    marks = np.empty(len(subjectArray), dtype=int)
    # 从用户处获取输入
    for i in range(len(subjectArray)):
        marks[i] = int(input(f"Enter marks for {subjectArray[i]}: "))
    # 将新学生追加到studentArray
    studentArray = np.append(studentArray, studentName)
    # 将新生的分数追加到studentArray
    marksArray = np.vstack((marksArray, marks))
    return studentArray, marksArray


# 以视觉愉悦的形式显示记录
def display_record(studentArray, subjectArray, marksArray):
    # 为Total、Average和Result创建一个新数组
    # 计算每个学生的总分
    totalArray = np.sum(marksArray, axis=1)
    # 计算每个学生的平均分数
    avgArray = np.mean(marksArray, axis=1)
    # 检查一行中的所有分数是否>=40，并相应地指定"通过"或"失败"
    resultArray = np.where(np.all(marksArray >= 40, axis=1), 'Pass', 'Fail')

    # 将总分、平均值和通过结果添加到标题
    headerArray = np.hstack(('Student/Subject', subjectArray, np.array(['Total', 'Average', 'Result'])))
    header = "|".join(headerArray)
    print(header)

    # 创建一个lengthArray用于格式化
    lengthArray = np.array([len(element) for element in headerArray])

    # 打印分隔线
    separator = "+".join(["-" * length for length in lengthArray])
    print(separator)

    # 打印每个学生的分数
    for i, student in enumerate(studentArray):
        row = f"{student :<{lengthArray[0]}}"
        row += ''.join(f"|{mark:<{lengthArray[col + 1]}}" for col, mark in enumerate(marksArray[i]))
        # 添加每个学生的总成绩、平均成绩和通过结果
        row += "|" + f"{totalArray[i]:<{lengthArray[6]}}"
        row += "|" + f"{avgArray[i]:<{lengthArray[7]}}"
        row += "|" + f"{resultArray[i]:<{lengthArray[8]}}"
        print(row)
    print(separator)


def obtain_results(studentArray, subjectArray, marksArray):
    # 数据部分
    # 每个科目的平均分数
    avgSubject = np.mean(marksArray, axis=0)

    # 分数的标准差和方差
    stdSubject = np.std(marksArray, axis=0)
    varSubject = np.var(marksArray, axis=0)
    stdStudents = np.std(marksArray, axis=1)
    varStudents = np.var(marksArray, axis=1)

    # 成绩最好和最差的学生
    topPerformer = studentArray[np.argmax(np.sum(marksArray, axis=1))]
    bottomPerformer = studentArray[np.argmin(np.sum(marksArray, axis=1))]

    # 科目比较
    easiestSubject = subjectArray[np.argmax(avgSubject)]
    hardestSubject = subjectArray[np.argmin(avgSubject)]

    # 总体指标
    totalAverage = np.mean(marksArray)
    totalStd = np.std(marksArray)
    totalVar = np.var(marksArray)

    # 分析和可视化部分
    # 学生总数
    print('Total Number of students: ', len(studentArray))

    # 每个科目的平均分数
    print('\nAverage Marks in Each Subject')
    for i, subject in enumerate(subjectArray):
        print('\t', subject, ':', avgSubject[i])

    # 分数的标准差和方差
    print('\nStandard Deviation and Variance per Subject')
    header = np.array(['Subject Name', 'Standard Deviation', 'Variance'])
    print("|".join(header))
    # 打印分隔线
    separator = "+".join(["-" * len(item) for item in header])
    print(separator)
    for i, subject in enumerate(subjectArray):
        row = f"{subject :<{len(header[0])}}" + '|' + f"{stdSubject[i] :<{len(header[1])}}" + '|' + f"{varSubject[i] :<{len(header[2])}}"
        print(row)

    print('\nStandard Deviation and Variance per Student')
    print("|".join(header))
    # 打印分隔线
    print(separator)
    for i, student in enumerate(studentArray):
        row = f"{student :<{len(header[0])}}" + '|' + f"{stdStudents[i] :<{len(header[1])}}" + '|' + f"{varStudents[i] :<{len(header[2])}}"
        print(row)

    # 成绩最好和最差的学生
    print('\nTop performer: ', topPerformer)
    print('Bottom performer:', bottomPerformer)

    # 科目比较
    print('\nEasiest Subject:', easiestSubject, '\nHardest Subject:', hardestSubject)

    # 总体指标
    print('\nMetrics across all Students and Subjects')
    print('Average Marks: ', totalAverage, '\nStandard Deviation: ', totalStd, '\nVariance: ', totalVar)


# 计算两个科目之间的相关性
def calculate_correlation(subject, studentArray, marksArray):
    print("科目索引：0-English, 1-Maths, 2-Science, 3-Social, 4-History")
    subject1 = int(input("请输入第一个科目的索引: "))
    subject2 = int(input("请输入第二个科目的索引: "))

    subject1Marks = marksArray[:, subject1]
    subject2Marks = marksArray[:, subject2]

    correlation = np.corrcoef(subject1Marks, subject2Marks)[0, 1]
    print(f"科目 '{subject[subject1]}' 和 '{subject[subject2]}' 之间的相关性: {correlation:.2f}")

    # 绘制折线图比较两个科目
    plt.figure(figsize=(10, 6))
    plt.plot(studentArray, subject1Marks, marker='o', label=subject[subject1], linewidth=2)
    plt.plot(studentArray, subject2Marks, marker='s', label=subject[subject2], linewidth=2)
    plt.xlabel('Students')
    plt.ylabel('Marks')
    plt.title(f'Comparison of {subject[subject1]} and {subject[subject2]} Marks')
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.ylim(0, 100)
    plt.tight_layout()
    plt.show()


# 分析成绩分布
def analyze_distribution(subject, studentArray, marksArray):
    subject_index = int(input("请输入要分析科目的索引 (0-4): "))

    subject_marks = marksArray[:, subject_index]

    # 创建直方图
    plt.figure(figsize=(12, 5))

    plt.subplot(1, 2, 1)
    plt.hist(subject_marks, bins=10, alpha=0.7, color='skyblue', edgecolor='black')
    plt.xlabel('Marks')
    plt.ylabel('Frequency')
    plt.title(f'Distribution of {subject[subject_index]} Marks')
    plt.grid(True, alpha=0.3)

    # 创建箱线图
    plt.subplot(1, 2, 2)
    plt.boxplot(subject_marks)
    plt.ylabel('Marks')
    plt.title(f'Box Plot of {subject[subject_index]} Marks')
    plt.grid(True, alpha=0.3)

    plt.tight_layout()
    plt.show()

    # 打印统计信息
    print(f"\n{subject[subject_index]} 科目统计信息:")
    print(f"平均分: {np.mean(subject_marks):.2f}")
    print(f"中位数: {np.median(subject_marks):.2f}")
    print(f"标准差: {np.std(subject_marks):.2f}")
    print(f"最高分: {np.max(subject_marks)}")
    print(f"最低分: {np.min(subject_marks)}")


def main():
    subject, students, marks = initialize_data()
    while True:
        print('-' * 75)
        choice = int(input(
            '1. 显示学生成绩\n2. 添加新学生记录\n3. 显示分析结果\n4. 科目相关性分析\n5. 成绩分布分析\n6. 退出\n\n请选择操作: '))
        print('-' * 75)

        if choice == 1:
            display_record(students, subject, marks)
        elif choice == 2:
            students, marks = add_record(students, subject, marks)
        elif choice == 3:
            obtain_results(students, subject, marks)
        elif choice == 4:
            calculate_correlation(subject, students, marks)
        elif choice == 5:
            analyze_distribution(subject, students, marks)
        elif choice == 6:
            print("程序退出，谢谢使用！")
            break
        else:
            print('无效选择，请重新输入！')


# 确保只有一个main函数被调用
if __name__ == "__main__":
    main()