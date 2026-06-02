# Creo 审图辅助工具

## 研究结论

### Creo Parametric API (Parametric Toolkit)

**支持情况**:
- Creo Parametric 提供 **PTC Creo Parametric API** (基于 C++ 和 Java)
- **不支持直接 Python 调用**，需要通过 C++ 或 Java 封装
- 主要用于自动化建模、仿真、创建工程图

**替代方案**:
| 方案 | 可行性 | 说明 |
|------|--------|------|
| STEP/IGES 解析 | ✅ 高 | 使用 `numpy-stl` / `meshio` |
| 尺寸自动提取 | ✅ 高 | `gmsh` + `meshio` 提取几何特征 |
| Creo 自动化脚本 | ⚠️ 中 | 需Creo Simulation 附加模块 |

## 文件格式

### STEP (ISO 10303)
- AP203/AP214 交换协议
- 包含完整几何和拓扑信息
- 可提取尺寸、装配关系

### IGES
- 老旧格式，支持率参差不齐
- 适合 2D 工程图转换

## 工具脚本

见 `scripts/` 目录

## 使用方式

```bash
cd D:\project\cc-p\creo-tools
pip install -r requirements.txt
python scripts/extract_dims.py "path/to/model.step"
```