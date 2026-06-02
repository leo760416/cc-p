#!/usr/bin/env python3
"""
股票分析脚本
"""

import sys
import json

def analyze_stock(stock_code):
    """分析股票数据"""
    try:
        import akshare as ak
        import pandas as pd

        df = ak.stock_zh_a_hist(symbol=stock_code, period="daily", start_date="20200101", end_date="")
        df = df.tail(30)

        latest = df.iloc[-1]
        prev = df.iloc[-2] if len(df) > 1 else latest
        change = (latest['close'] - prev['close']) / prev['close'] * 100

        df['MA5'] = df['close'].rolling(5).mean()
        df['MA10'] = df['close'].rolling(10).mean()
        df['MA20'] = df['close'].rolling(20).mean()

        latest_ma5 = df['MA5'].iloc[-1]
        latest_ma10 = df['MA10'].iloc[-1]
        latest_ma20 = df['MA20'].iloc[-1]

        signal = "观望"
        if latest_ma5 > latest_ma10 > latest_ma20:
            signal = "多头排列 - 买入信号"
        elif latest_ma5 < latest_ma10 < latest_ma20:
            signal = "空头排列 - 卖出信号"

        return {
            "stock": stock_code,
            "close": float(latest['close']),
            "change_pct": round(change, 2),
            "ma5": round(float(latest_ma5), 2),
            "ma10": round(float(latest_ma10), 2),
            "ma20": round(float(latest_ma20), 2),
            "signal": signal
        }

    except Exception as e:
        return {"error": str(e)}


if __name__ == "__main__":
    if len(sys.argv) > 1:
        result = analyze_stock(sys.argv[1])
        print(json.dumps(result, ensure_ascii=False, indent=2))