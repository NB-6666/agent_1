import json
orders = {
    "1001": {
        "product": "机械键盘",
        "tracking_number": "SF888888"
    },
    "1002": {
        "product": "鼠标",
        "tracking_number": "SF666666"
    },
    "1003": {
        "product": "显示器",
        "tracking_number": "SF999999"
    }
}

logistics = {
    "SF888888": {
        "status": "运输中",
        "location": "上海转运中心",
        "estimated_delivery": "明天"
    },
    "SF666666": {
        "status": "已签收",
        "location": "北京市",
        "estimated_delivery": "已送达"
    },
    "SF999999": {
        "status": "派送中",
        "location": "深圳市",
        "estimated_delivery": "今天下午"
    }
}

def get_logistics(tracking_number):
    # 在这里编写你的查询逻辑

    if 	tracking_number in 	logistics:
        return 	logistics.get(tracking_number)
    else:
        return {"error": "物流信息不存在"}



def get_order(order_id):
    # 在这里编写你的查询逻辑

    if order_id in orders:
        return orders.get(order_id)
    else:
        return {"error": "订单不存在"}

tools = [
    {
        "type": "function",
        "function": {
            "name": "get_order",
            "description": "根据订单号查询商品信息和快递单号",
            "parameters": {
                "type": "object",
                "properties": {
                    "order_id": {
                        "type": "string",
                        "description": "需要查询的订单编号"
                    }
                },
                "required": ["order_id"]
            }
            
        }
    },

    {
         "type": "function",
                "function": {
                    "name": "get_logistics",
                    "description": "	根据快递单号查询物流状态、当前位置和预计送达时间",
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "tracking_number": {
                                "type": "string",
                                "description": "需要查询的快递单号，可以由用户直接提供，也可以通过 get_order 工具获取号"
                            }
                        },
                        "required": ["tracking_number"]
                    }
                }
    }

]


tool_map = {
    "get_order": get_order,
    "get_logistics": get_logistics
}

def execute_tool(tool_name, tool_arguments):

    try:
        arguments = json.loads(tool_arguments)
        func = tool_map.get(tool_name)

        if func is None:
            result = {"error": "工具不存在"}
        else:
            result = func(**arguments)

    except json.JSONDecodeError as e:
        print("JSON解析失败：", e)
        result = {"error": "参数不是合法的JSON格式，请重新生成参数"}

    except  TypeError as e:
        print("工具调用失败：", e)
        result = {"error": "工具调用失败，请检查参数名称和类型"}

    return result
