import csv
from typing import List, Any, Dict, Optional, Tuple

def import_from_csv(file_path: str) -> Tuple[List[Dict[str, str]], List[str]]:
    """
    从 CSV 文件导入用户数据
    
    支持的列名（不区分大小写）：
    - user_id, 用户ID, id: 用户ID（必填）
    - name, 姓名, 用户名: 姓名（必填）
    - phone, 电话, 手机号: 电话（可选）
    - department, 部门, 科室: 部门（可选）
    
    参数:
        file_path: CSV 文件路径
    
    返回:
        (用户数据列表, 错误信息列表)
    """
    users = []
    errors = []
    
    try:
        with open(file_path, 'r', encoding='utf-8-sig') as f:
            reader = csv.DictReader(f)
            
            # 获取表头并标准化
            headers = [h.strip().lower() for h in reader.fieldnames] if reader.fieldnames else []
            
            # 检查必填字段
            required_fields = ['user_id', '用户id', 'id', 'name', '姓名', '用户名']
            has_user_id = any(f in headers for f in ['user_id', '用户id', 'id'])
            has_name = any(f in headers for f in ['name', '姓名', '用户名'])
            
            if not has_user_id:
                errors.append("缺少必填列：用户ID（列名可为 user_id、用户ID 或 id）")
                return [], errors
            
            if not has_name:
                errors.append("缺少必填列：姓名（列名可为 name、姓名 或 用户名）")
                return [], errors
            
            # 读取数据
            for row_num, row in enumerate(reader, start=2):
                user = {}
                
                # 获取 user_id
                if 'user_id' in row:
                    user['user_id'] = row['user_id'].strip()
                elif '用户id' in row:
                    user['user_id'] = row['用户id'].strip()
                elif 'id' in row:
                    user['user_id'] = row['id'].strip()
                
                # 获取 name
                if 'name' in row:
                    user['name'] = row['name'].strip()
                elif '姓名' in row:
                    user['name'] = row['姓名'].strip()
                elif '用户名' in row:
                    user['name'] = row['用户名'].strip()
                
                # 验证必填字段
                if not user.get('user_id'):
                    errors.append(f"第 {row_num} 行：用户ID不能为空")
                    continue
                
                if not user.get('name'):
                    errors.append(f"第 {row_num} 行：姓名不能为空")
                    continue
                
                # 获取可选字段
                user['phone'] = ""
                if 'phone' in row:
                    user['phone'] = row['phone'].strip()
                elif '电话' in row:
                    user['phone'] = row['电话'].strip()
                elif '手机号' in row:
                    user['phone'] = row['手机号'].strip()
                
                user['department'] = ""
                if 'department' in row:
                    user['department'] = row['department'].strip()
                elif '部门' in row:
                    user['department'] = row['部门'].strip()
                elif '科室' in row:
                    user['department'] = row['科室'].strip()
                
                users.append(user)
        
        return users, errors
        
    except Exception as e:
        errors.append(f"读取 CSV 文件失败：{str(e)}")
        return [], errors

def import_from_excel(file_path: str) -> Tuple[List[Dict[str, str]], List[str]]:
    """
    从 Excel 文件导入用户数据
    
    支持的列名（不区分大小写）：
    - user_id, 用户ID, id: 用户ID（必填）
    - name, 姓名, 用户名: 姓名（必填）
    - phone, 电话, 手机号: 电话（可选）
    - department, 部门, 科室: 部门（可选）
    
    参数:
        file_path: Excel 文件路径（支持 .xlsx 和 .xls）
    
    返回:
        (用户数据列表, 错误信息列表)
    """
    users = []
    errors = []
    
    try:
        # 尝试使用 openpyxl
        from openpyxl import load_workbook
        
        wb = load_workbook(file_path, read_only=True, data_only=True)
        ws = wb.active
        
        # 获取表头
        headers = []
        header_row = next(ws.iter_rows(min_row=1, max_row=1, values_only=True))
        headers = [str(h).strip().lower() if h else "" for h in header_row]
        
        # 检查必填字段
        has_user_id = any(f in headers for f in ['user_id', '用户id', 'id'])
        has_name = any(f in headers for f in ['name', '姓名', '用户名'])
        
        if not has_user_id:
            errors.append("缺少必填列：用户ID（列名可为 user_id、用户ID 或 id）")
            return [], errors
        
        if not has_name:
            errors.append("缺少必填列：姓名（列名可为 name、姓名 或 用户名）")
            return [], errors
        
        # 读取数据
        for row_num, row in enumerate(ws.iter_rows(min_row=2, values_only=True), start=2):
            if all(cell is None for cell in row):
                continue
            
            user = {}
            
            # 获取各列数据
            for col_idx, header in enumerate(headers):
                if col_idx >= len(row):
                    value = ""
                else:
                    value = str(row[col_idx]).strip() if row[col_idx] is not None else ""
                
                if header in ['user_id', '用户id', 'id']:
                    user['user_id'] = value
                elif header in ['name', '姓名', '用户名']:
                    user['name'] = value
                elif header in ['phone', '电话', '手机号']:
                    user['phone'] = value
                elif header in ['department', '部门', '科室']:
                    user['department'] = value
            
            # 确保有所有字段
            user.setdefault('phone', '')
            user.setdefault('department', '')
            
            # 验证必填字段
            if not user.get('user_id'):
                errors.append(f"第 {row_num} 行：用户ID不能为空")
                continue
            
            if not user.get('name'):
                errors.append(f"第 {row_num} 行：姓名不能为空")
                continue
            
            users.append(user)
        
        wb.close()
        return users, errors
        
    except ImportError:
        # 如果没有 openpyxl，尝试使用 xlrd（仅支持 .xls）
        try:
            import xlrd
            
            wb = xlrd.open_workbook(file_path)
            ws = wb.sheet_by_index(0)
            
            # 获取表头
            headers = []
            if ws.nrows > 0:
                headers = [str(cell.value).strip().lower() for cell in ws.row(0)]
            
            # 检查必填字段
            has_user_id = any(f in headers for f in ['user_id', '用户id', 'id'])
            has_name = any(f in headers for f in ['name', '姓名', '用户名'])
            
            if not has_user_id:
                errors.append("缺少必填列：用户ID（列名可为 user_id、用户ID 或 id）")
                return [], errors
            
            if not has_name:
                errors.append("缺少必填列：姓名（列名可为 name、姓名 或 用户名）")
                return [], errors
            
            # 读取数据
            for row_num in range(1, ws.nrows):
                row = ws.row(row_num)
                
                user = {}
                
                # 获取各列数据
                for col_idx, header in enumerate(headers):
                    if col_idx >= len(row):
                        value = ""
                    else:
                        cell = row[col_idx]
                        if cell.ctype == xlrd.XL_CELL_NUMBER:
                            value = str(int(cell.value)) if cell.value.is_integer() else str(cell.value)
                        else:
                            value = str(cell.value).strip() if cell.value else ""
                    
                    if header in ['user_id', '用户id', 'id']:
                        user['user_id'] = value
                    elif header in ['name', '姓名', '用户名']:
                        user['name'] = value
                    elif header in ['phone', '电话', '手机号']:
                        user['phone'] = value
                    elif header in ['department', '部门', '科室']:
                        user['department'] = value
                
                # 确保有所有字段
                user.setdefault('phone', '')
                user.setdefault('department', '')
                
                # 验证必填字段
                if not user.get('user_id'):
                    errors.append(f"第 {row_num + 1} 行：用户ID不能为空")
                    continue
                
                if not user.get('name'):
                    errors.append(f"第 {row_num + 1} 行：姓名不能为空")
                    continue
                
                users.append(user)
            
            return users, errors
            
        except ImportError:
            errors.append("未安装 Excel 处理库。请安装 openpyxl（用于 .xlsx）或 xlrd（用于 .xls）")
            return [], errors
            
    except Exception as e:
        errors.append(f"读取 Excel 文件失败：{str(e)}")
        return [], errors

def import_users_from_file(file_path: str) -> Tuple[List[Dict[str, str]], List[str]]:
    """
    从文件导入用户数据，自动识别文件类型
    
    参数:
        file_path: 文件路径（支持 .csv, .xlsx, .xls）
    
    返回:
        (用户数据列表, 错误信息列表)
    """
    if file_path.lower().endswith('.csv'):
        return import_from_csv(file_path)
    elif file_path.lower().endswith(('.xlsx', '.xls')):
        return import_from_excel(file_path)
    else:
        return [], ["不支持的文件格式。请使用 CSV (.csv) 或 Excel (.xlsx/.xls) 文件"]

def export_to_csv(data: List[List[Any]], headers: List[str], file_path: str) -> bool:
    """
    导出数据到CSV文件
    
    参数:
        data: 要导出的数据，二维列表
        headers: 表头列表
        file_path: 保存文件路径
    
    返回:
        是否导出成功
    """
    try:
        with open(file_path, 'w', newline='', encoding='utf-8-sig') as f:
            writer = csv.writer(f)
            # 写入表头
            writer.writerow(headers)
            # 写入数据
            writer.writerows(data)
        return True
    except Exception as e:
        print(f"导出CSV失败: {e}")
        return False

def export_to_excel(data: List[List[Any]], headers: List[str], file_path: str) -> bool:
    """
    导出数据到Excel文件
    
    参数:
        data: 要导出的数据，二维列表
        headers: 表头列表
        file_path: 保存文件路径
    
    返回:
        是否导出成功
    """
    try:
        # 尝试使用 openpyxl
        from openpyxl import Workbook
        from openpyxl.styles import Font, Alignment, Border, Side, PatternFill
        
        wb = Workbook()
        ws = wb.active
        ws.title = "数据导出"
        
        # 设置表头样式
        header_font = Font(bold=True, size=12, color="FFFFFF")
        header_fill = PatternFill(start_color="409EFF", end_color="409EFF", fill_type="solid")
        header_alignment = Alignment(horizontal="center", vertical="center")
        thin_border = Border(
            left=Side(style='thin'),
            right=Side(style='thin'),
            top=Side(style='thin'),
            bottom=Side(style='thin')
        )
        
        # 写入表头
        for col, header in enumerate(headers, 1):
            cell = ws.cell(row=1, column=col, value=header)
            cell.font = header_font
            cell.fill = header_fill
            cell.alignment = header_alignment
            cell.border = thin_border
        
        # 写入数据
        data_alignment = Alignment(horizontal="center", vertical="center")
        
        for row_idx, row_data in enumerate(data, 2):
            for col_idx, cell_value in enumerate(row_data, 1):
                cell = ws.cell(row=row_idx, column=col_idx, value=cell_value)
                cell.alignment = data_alignment
                cell.border = thin_border
        
        # 调整列宽
        for col in ws.columns:
            max_length = 0
            column = col[0].column_letter
            for cell in col:
                try:
                    if len(str(cell.value)) > max_length:
                        max_length = len(str(cell.value))
                except:
                    pass
            adjusted_width = min(max_length + 2, 50)
            ws.column_dimensions[column].width = adjusted_width
        
        # 冻结首行
        ws.freeze_panes = 'A2'
        
        wb.save(file_path)
        return True
        
    except ImportError:
        # 如果没有 openpyxl，尝试使用 xlsxwriter
        try:
            import xlsxwriter
            
            workbook = xlsxwriter.Workbook(file_path)
            worksheet = workbook.add_worksheet("数据导出")
            
            # 设置表头样式
            header_format = workbook.add_format({
                'bold': True,
                'font_size': 12,
                'bg_color': '#409EFF',
                'font_color': '#FFFFFF',
                'align': 'center',
                'valign': 'vcenter',
                'border': 1
            })
            
            # 设置数据样式
            data_format = workbook.add_format({
                'align': 'center',
                'valign': 'vcenter',
                'border': 1
            })
            
            # 写入表头
            for col, header in enumerate(headers):
                worksheet.write(0, col, header, header_format)
            
            # 写入数据
            for row_idx, row_data in enumerate(data, 1):
                for col_idx, cell_value in enumerate(row_data):
                    worksheet.write(row_idx, col_idx, cell_value, data_format)
            
            # 调整列宽
            for col_idx, header in enumerate(headers):
                max_length = len(str(header))
                for row_data in data:
                    try:
                        if len(str(row_data[col_idx])) > max_length:
                            max_length = len(str(row_data[col_idx]))
                    except:
                        pass
                worksheet.set_column(col_idx, col_idx, min(max_length + 2, 50))
            
            # 冻结首行
            worksheet.freeze_panes(1, 0)
            
            workbook.close()
            return True
            
        except ImportError:
            # 如果都没有，回退到CSV
            print("未安装 openpyxl 或 xlsxwriter，将导出为 CSV 格式")
            csv_path = file_path.replace('.xlsx', '.csv')
            return export_to_csv(data, headers, csv_path)
    except Exception as e:
        print(f"导出Excel失败: {e}")
        return False
