def animation_css():
    return """
    <style>
    body {
        background-color: #0e1117;
        color: #ffffff;
    }

    .card {
        background: linear-gradient(135deg, #1f2937, #111827);
        padding: 18px;
        border-radius: 16px;
        margin-bottom: 16px;
        box-shadow: 0 8px 20px rgba(0,0,0,0.4);
        transition: transform 0.3s ease, box-shadow 0.3s ease;
        animation: fadeIn 0.6s ease-in;
    }

    .card:hover {
        transform: translateY(-6px);
        box-shadow: 0 12px 30px rgba(0,0,0,0.6);
    }

    .card h4 {
        color: #60a5fa;
        margin-bottom: 6px;
    }

    .card a {
        color: #34d399;
        text-decoration: none;
        font-weight: bold;
    }

    @keyframes fadeIn {
        from {
            opacity: 0;
            transform: translateY(10px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    </style>
    """
