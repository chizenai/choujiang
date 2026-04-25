import csv
from typing import List, Any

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
