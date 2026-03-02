from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.urls import reverse
import json
from product.models import Product

def chatbot_view(request):
    return render(request, 'chatbot/chatbot.html')

@csrf_exempt
def send_message(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        user_message = data.get('message')
        
        # Rule-based AI logic
        user_message_lower = user_message.lower()
        if "hello" in user_message_lower or "hi" in user_message_lower:
            bot_response = "Hello! How can I help you today?"
        elif "product" in user_message_lower:
            products = Product.objects.filter(name__icontains=user_message_lower)
            if products.exists():
                bot_response = "Here are some products that match your query:\n"
                for product in products:
                    product_url = request.build_absolute_uri(reverse("product_detail", args=[product.pk]))
                    bot_response += f"- <a href=\"{product_url}\">{product.name}</a><br>"
            else:
                bot_response = "I couldn't find any products matching your query. Please try searching for a different product."
        elif "order" in user_message_lower:
            bot_response = "Please provide your order number so I can assist you with your order status."
        elif "shipping" in user_message_lower:
            bot_response = "Shipping usually takes 3-5 business days. Do you have a specific order in mind?"
        elif "payment" in user_message_lower:
            bot_response = "We accept various payment methods, including credit cards and PayPal. Is there a specific payment issue you're facing?"
        elif "return" in user_message_lower:
            bot_response = "Our return policy allows returns within 30 days of purchase. Please visit our returns page for more details."
        elif "thank" in user_message_lower or "bye" in user_message_lower:
            bot_response = "You're welcome! Have a great day!"
        else:
            bot_response = "I'm sorry, I don't understand that. Can you please rephrase your question or ask about products, orders, or shipping?"
        
        return JsonResponse({'response': bot_response})
    return JsonResponse({'error': 'Invalid request'}, status=400)
