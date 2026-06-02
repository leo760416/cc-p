require('dotenv').config();
const express = require('express');
const lark = require('@larksuiteoapi/node-sdk');

const appId = process.env.FEISHU_APP_ID;
const appSecret = process.env.FEISHU_APP_SECRET;

if (!appId || !appSecret) {
  console.error('❌ 缺少飞书凭证，请检查 .env 文件');
  process.exit(1);
}

const larkClient = new lark.Client({ appId, appSecret });
const app = express();
app.use(express.json());

const PORT = process.env.PORT || 3000;

async function getTenantToken() {
  try {
    const resp = await larkClient.authen.v3.tenantAccessToken.create({
      data: { app_id: appId, app_secret: appSecret }
    });
    return resp.data.tenant_access_token;
  } catch (e) {
    console.error('获取 token 失败:', e);
    return null;
  }
}

async function sendMessage(receiveId, msgContent) {
  const token = await getTenantToken();
  if (!token) return false;

  try {
    await larkClient.im.v1.message.create({
      data: {
        receive_id: receiveId,
        msg_type: 'text',
        content: JSON.stringify({ text: msgContent })
      },
      params: { receive_id_type: 'open_id' }
    });
    return true;
  } catch (e) {
    console.error('发送消息失败:', e);
    return false;
  }
}

app.get('/', (req, res) => {
  res.json({
    name: '飞书机器人',
    status: 'running',
    version: '1.0.0',
    capabilities: ['需求管理', '任务状态查询', '会议纪要', '知识库检索']
  });
});

app.get('/health', (req, res) => {
  res.json({ status: 'ok', timestamp: new Date().toISOString() });
});

app.post('/webhook/event', async (req, res) => {
  const { header, event } = req.body;
  console.log('收到事件:', header?.event_type, event?.open_id);

  if (header?.event_type === 'im.message.receive_v1') {
    const message = event?.message;
    if (message?.msg_type === 'text') {
      const content = JSON.parse(message?.content || '{}');
      const text = content?.text || '';
      const openId = message?.open_id;

      if (text.startsWith('/帮助')) {
        await sendMessage(openId, '可用命令：\n/帮助 - 显示此消息\n/状态 - 查看项目状态\n/需求 - 查看需求列表');
      } else if (text.startsWith('/状态')) {
        await sendMessage(openId, '📊 项目状态\n\n咖啡机项目：进行中\n果蔬净化器项目：规划中');
      } else if (text.startsWith('/需求')) {
        await sendMessage(openId, '📋 当前需求\n\nP0: 咖啡机温控优化\nP1: 果蔬净化器降噪改进');
      } else {
        await sendMessage(openId, `收到消息: ${text}\n\n输入 /帮助 查看可用命令`);
      }
    }
  }

  res.json({ code: 0 });
});

app.listen(PORT, () => {
  console.log(`✅ 飞书机器人服务启动，端口: ${PORT}`);
  console.log(`📱 Webhook 端点: http://localhost:${PORT}/webhook/event`);
});

module.exports = { app, sendMessage };