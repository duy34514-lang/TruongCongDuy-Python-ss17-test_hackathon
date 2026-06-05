def check_string(string):
    while True:
        string_out = input(f'vui lòng nhập {string}: ').strip()
        if not string_out:
            print(f'{string} không hợp lệ, vui lòng nhập lại')
            continue
        return string_out


def check_int(string, left=None, right=None):
    while True:
        try:
            if left is None and right is None:
                return int(input(f'nhập {string}: '))

            if left is not None and right is not None:
                int_out = int(
                    input(f'nhập {string} trong khoảng {left}-{right}: '))
                if int_out < left or int_out > right:
                    print(
                        f'nhập {string} trong khoảng {left}-{right}, nhập lại')
                    continue
                return int_out

            if left is None and right is not None:
                int_out = int(
                    input(f'nhập {string} không được lớn hơn {right}: '))
                if int_out > right:
                    print(
                        f'nhập {string} không được lớn hơn {right}, nhập lại')
                    continue
                return int_out

            if left is not None and right is None:
                int_out = int(
                    input(f'nhập {string} không được bé hơn {left}: '))
                if int_out < left:
                    print(
                        f'nhập {string} không được bé hơn {left}, nhập lại')
                    continue
                return int_out

        except ValueError:
            print('vui lòng nhập số')


def check_float(string, left=None, right=None):
    while True:
        try:
            if left is None and right is None:
                return float(input(f'nhập {string}: '))

            if left is not None and right is not None:
                float_out = float(
                    input(f'nhập {string} trong khoảng {left}-{right}: '))
                if float_out < left or float_out > right:
                    print(
                        f'nhập {string} trong khoảng {left}-{right}, nhập lại')
                    continue
                return float_out

            if left is None and right is not None:
                float_out = float(
                    input(f'nhập {string} không được lớn hơn {right}: '))
                if float_out > right:
                    print(
                        f'nhập {string} không được lớn hơn {right}, nhập lại')
                    continue
                return float_out

            if left is not None and right is None:
                float_out = float(
                    input(f'nhập {string} không được bé hơn {left}: '))
                if float_out < left:
                    print(
                        f'nhập {string} không được bé hơn {left}, nhập lại')
                    continue
                return float_out
        except ValueError:
            print('vui lòng nhập số')


def infomation(students):
    print('----- Hiển thi thông tin sinh viên -----')
    if not students:
        print('hiện chưa có sinh viên')
        return
    print(f'{'Mã SV':<6} | {'Tên SV':<30} | {'Toán':<5} | {'Ly':<5} | {'Hóa':<5} | {'avg':<5} | {'Xếp loại':<8}')
    for item in students:
        print(f'{item['st_id']:<6} | {item['st_name']:<30} | {item['math']:<5} | {item['physics']:<5} | {item['chemistry']:<5} | {item['point_avg']:<5.2f} | {item['rating']:<8}')


def exist(students, key, seach):
    flag = []
    for i, item in enumerate(students):
        if item[key] == seach:
            flag.append(i)
    # print(flag)
    return flag


def add_student(students=None):
    while True:
        new_st_id = check_string('mã sinh viên').upper()
        if exist(students, 'st_id', new_st_id) != []:
            print('mã sinh viên đã tồn lại, vui lòng nhập lại')
            continue
        new_st_name = check_string('tên sinh viên').lower().title()
        new_math = check_float('nhập điểm toán', 1, 10)
        new_physics = check_float('nhập điểm lý', 1, 10)
        new_chemistry = check_float('nhập điểm hóa', 1, 10)
        new_avg = (new_math+new_physics+new_chemistry)/3
        new_rating = 'giỏi' if new_avg > 8.5 else 'khá' if new_avg > 7 else 'yếu'
        students.append({'st_id': new_st_id,
                         'st_name': new_st_name,
                         'math': new_math,
                        'physics': new_physics,
                         'chemistry': new_chemistry,
                         'point_avg': new_avg,
                         'rating': new_rating})
        return students


def update(students):
    seach = check_string('nhập mã sinh viên muốn cập nhật').upper()
    index = exist(students, 'st_id', seach)
    if index == []:
        print('không có sinh viên cần cập nhật')
        return students
    else:
        choice = check_int('cập nhật 1:toán, 2:lý, 3:hóa ', 1, 3)
        match choice:
            case 1:
                students[index[0]]['math'] = check_int('điểm toán mới', 1, 10)
            case 2:
                students[index[0]]['physics'] = check_int('điểm lý mới', 1, 10)
            case 3:
                students[index[0]]['chemistry'] = check_int(
                    'điểm hóa mới', 1, 10)
        students[index[0]]['point_avg'] = (
            students[index[0]]['math'] + students[index[0]]['physics'] + students[index[0]]['chemistry'])/3
        students[index[0]]['rating'] = 'giỏi' if students[index[0]
                                                          ]['point_avg'] > 8.5 else 'khá' if students[index[0]]['point_avg'] > 7 else 'yếu'
    return students


def delete_students(students):
    seach = check_string('mã sinh viên muốn xóa').upper()
    index = exist(students, 'st_id', seach)
    if index == []:
        print('không có sinh viên bạn muốn xóa')
        return students
    else:
        while True:
            choice = check_string('bạn có muốn xóa y/n').lower()
            if choice not in ['y', 'n']:
                # print(index[0])
                print('vui lòng chọn y/n')
                continue
            if choice == 'y':
                del students[index[0]]
                print('Bạn đã thiến thành công')
                return students
            elif choice == 'n':
                print('gút lắc')
                return students


def seach_name_student(students):
    new_students = []
    seach_name = check_string('tên bạn muốn tìm').lower().title()
    index = exist(students, 'st_name', seach_name)
    for i in index:
        new_students.append(students[i])
    return new_students


def statistical(students, rank):
    new_student_ofrank = []
    index = exist(students, 'rating', rank)
    for item in index:
        new_student_ofrank.append(students[item])
    return new_student_ofrank


def main():
    students = [{
        'st_id': 'SV001',
        'st_name': 'Nguyen Van A',
        'math': 8.5,
        'physics': 7.0,
        'chemistry': 9.0,
        'point_avg': 8.17,
        'rating': 'giỏi'
    },
        {
        'st_id': 'SV002',
        'st_name': 'Nguyen Van A',
        'math': 8.5,
        'physics': 7.0,
        'chemistry': 9.0,
        'point_avg': 8.17,
        'rating': 'giỏi'
    }]
    while True:
        print('''
            1: Hiển thị danh sách sinh viên
            2: Tiếp nhận sinh viên
            3: Cập nhật kết quả học tập
            4: Xoá sinh viên
            5: Tìm kiếm sinh viên
            6: Thống kê điểm TB
            7: phân loại học lực
            8: thoát
              ''')
        choice = check_int('chức năng', 1, 8)
        match choice:
            case 1:
                infomation(students)
            case 8:
                print('gút lắc')
                break
            case 2:
                students = add_student(students)
            case 3:
                students = update(students)
            case 4:
                students = delete_students(students)
            case 5:
                infomation(seach_name_student(students))
            case 6:
                list_rank = ['giỏi', 'khá', 'yếu']
                for item in list_rank:
                    infomation(statistical(students, item))
                    print(
                        f'tổng số học sinh {item} là: {len(statistical(students, item))}')


main()
