const fs = require('fs');

const envPath = 'D:/project/cc-p/feishu-bot/.env';
const examplePath = 'D:/project/cc-p/feishu-bot/.env.example';
const apiTxtPath = 'D:/project/cc-p/飞书API.txt';

if (fs.existsSync(apiTxtPath) && !fs.existsSync(envPath)) {
  const apiContent = fs.readFileSync(apiTxtPath, 'utf-8');
  const lines = apiContent.split('\n');
  let appId = '', appSecret = '';

  for (const line of lines) {
    if (line.startsWith('App ID：') || line.startsWith('App ID:')) {
      appId = line.split(/[：:]/)[1].trim();
    }
    if (line.startsWith('App Secret：') || line.startsWith('App Secret:')) {
      appSecret = line.split(/[：:]/)[1].trim();
    }
  }

  if (appId && appSecret) {
    fs.writeFileSync(envPath, `FEISHU_APP_ID=${appId}\nFEISHU_APP_SECRET=${appSecret}\n`);
    console.log('✅ 飞书凭证已配置到 .env');
  }
}

module.exports = {
  appId: process.env.FEISHU_APP_ID || '',
  appSecret: process.env.FEISHU_APP_SECRET || ''
};