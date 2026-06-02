#!/usr/bin/env python3
"""
STEP/IGES 文件尺寸提取工具
从 CAD 文件中提取基本几何尺寸信息
"""

import sys
import json
from pathlib import Path

def extract_dimensions_from_step(filepath):
    """从 STEP 文件提取尺寸信息"""
    try:
        import meshio
        import numpy as np

        cells = meshio.read(filepath).cells
        points = meshio.read(filepath).points

        x_min, y_min, z_min = points.min(axis=0)
        x_max, y_max, z_max = points.max(axis=0)

        length = x_max - x_min
        width = y_max - y_min
        height = z_max - z_min

        return {
            "file": str(filepath),
            "bounding_box": {
                "x": {"min": float(x_min), "max": float(x_max)},
                "y": {"min": float(y_min), "max": float(y_max)},
                "z": {"min": float(z_min), "max": float(z_max)}
            },
            "dimensions": {
                "length_mm": round(float(length), 2),
                "width_mm": round(float(width), 2),
                "height_mm": round(float(height), 2)
            },
            "vertex_count": len(points)
        }

    except ImportError as e:
        return {"error": f"缺少依赖: {e}", "hint": "pip install numpy-stl meshio"}
    except Exception as e:
        return {"error": f"解析失败: {e}"}


def main():
    if len(sys.argv) < 2:
        print("用法: python extract_dims.py <step文件路径>")
        sys.exit(1)

    filepath = Path(sys.argv[1])
    if not filepath.exists():
        print(f"文件不存在: {filepath}")
        sys.exit(1)

    result = extract_dimensions_from_step(filepath)

    if "error" in result:
        print(f"错误: {result['error']}")
        sys.exit(1)

    print("=" * 50)
    print(f"文件: {result['file']}")
    print("尺寸 (mm):")
    print(f"  长度: {result['dimensions']['length_mm']}")
    print(f"  宽度: {result['dimensions']['width_mm']}")
    print(f"  高度: {result['dimensions']['height_mm']}")

    output_path = filepath.with_suffix('.dims.json')
    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(result, f, indent=2, ensure_ascii=False)
    print(f"结果已保存到: {output_path}")


if __name__ == "__main__":
    main()