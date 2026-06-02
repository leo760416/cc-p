#!/usr/bin/env python3
"""
获取股票行情数据
使用 AKShare 获取国内股票数据
"""

import sys
import json
from datetime import datetime, timedelta

def fetch_stock_data(stock_code, days=30):
    """获取股票历史数据"""
    try:
        import akshare as ak
        import pandas as pd

        df = ak.stock_zh_a_hist(symbol=stock_code, period="daily", start_date="20200101", end_date="")
        df = df.tail(days)

        return {
            "stock": stock_code,
            "data": df.to_dict(orient='records'),
            "count": len(df)
        }

    except ImportError:
        return {"error": "请先安装 akshare: pip install akshare"}
    except Exception as e:
        return {"error": f"获取数据失败: {e}"}


def main():
    if len(sys.argv) < 2:
        print("用法: python fetch_data.py <股票代码> [天数]")
        sys.exit(1)

    stock_code = sys.argv[1]
    days = int(sys.argv[2]) if len(sys.argv) > 2 else 30

    result = fetch_stock_data(stock_code, days)

    if "error" in result:
        print(f"错误: {result['error']}")
        sys.exit(1)

    print(f"股票 {stock_code} 近 {result['count']} 天数据:")


if __name__ == "__main__":
    main()