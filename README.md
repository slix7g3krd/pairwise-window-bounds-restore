# pairwise-window-bounds-restore

## 领域

应用开发

## 主题

窗口位置越界恢复

## 说明

位置按可见区域校验、尺寸按缩放比例归档、配置按范围夹取。

## 目录

- `desktop/__init__.py`
- `desktop/winbounds.py`：15 个待实现函数，当前全部抛出 `NotImplementedError`
- `tests/test_winbounds.py`：15 个参数化用例
- `conftest.py`：把仓库根目录加入 `sys.path`

## 运行

```bash
python -m pytest -q
```

初始状态：15 个用例全部失败。
