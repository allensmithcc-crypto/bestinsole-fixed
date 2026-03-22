#!/usr/bin/env python3
"""
BestInsole 外贸独立站主程序 - Vercel优化版
"""

from flask import Flask, render_template, request, redirect, url_for, flash
import os

app = Flask(__name__)
app.secret_key = 'your-secret-key-here'

# 产品信息
PRODUCTS = [
    {
        'id': 1,
        'name': 'Heavy Duty Work Boot Insoles',
        'price': 29.99,
        'description': 'Premium heavy-duty insoles designed for work boots',
        'features': [
            'Shock absorption technology',
            'Anti-fatigue design',
            'Moisture-wicking material',
            'Durable construction'
        ],
        'image': 'insole1.jpg'
    },
    {
        'id': 2,
        'name': 'Industrial Strength Insoles',
        'price': 34.99,
        'description': 'Extra-heavy duty insoles for industrial environments',
        'features': [
            'Reinforced arch support',
            'Extended wear durability',
            'Temperature regulation',
            'Slip-resistant surface'
        ],
        'image': 'insole2.jpg'
    }
]

@app.route('/')
def index():
    """首页"""
    return render_template('index.html', products=PRODUCTS)

@app.route('/products')
def products():
    """产品页面"""
    return render_template('products.html', products=PRODUCTS)

@app.route('/about')
def about():
    """关于我们页面"""
    return render_template('about.html')

@app.route('/contact')
def contact():
    """联系我们页面"""
    return render_template('contact.html')

@app.route('/submit_contact', methods=['POST'])
def submit_contact():
    """处理联系表单提交"""
    name = request.form.get('name')
    email = request.form.get('email')
    message = request.form.get('message')
    
    # 这里可以添加邮件发送功能
    flash('Thank you for your message! We will get back to you soon.')
    return redirect(url_for('contact'))

# Vercel需要这个处理
@app.route('/api')
def api():
    """API路由 - Vercel需要"""
    return "API endpoint"

if __name__ == '__main__':
    # 确保模板和静态文件夹存在
    os.makedirs('templates', exist_ok=True)
    os.makedirs('static/css', exist_ok=True)
    os.makedirs('static/js', exist_ok=True)
    os.makedirs('static/images', exist_ok=True)
    
    print("🚀 BestInsole 网站启动中...")
    print("📱 访问地址: http://localhost:8080")
    print("💡 按 Ctrl+C 停止服务器")
    
    # Vercel部署配置
    port = int(os.environ.get('PORT', 8080))
    
    # 使用不同的端口
    app.run(debug=False, host='0.0.0.0', port=port)
