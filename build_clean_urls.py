<!DOCTYPE html>
<html lang="vi">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title id="dynamicTitle">XENOW.VN - Di Chuyển Tiết Kiệm</title>
    
    <meta property="og:type" content="article">
    <meta property="og:url" id="ogUrl" content="https://xenow.vn/">
    <meta property="og:title" id="ogTitle" content="XENOW.VN | Dịch Vụ Di Chuyển Tiết Kiệm">
    <meta property="og:description" id="ogDesc" content="Thông tin tuyến đường & dịch vụ đưa đón liên tỉnh tiết kiệm. Hotline tư vấn nhanh: 0917 918 586.">
    <meta property="og:image" id="ogImage" content="https://i.ibb.co/Y4VSV1W9/ezgif-resized.jpg">

    <style id="instant-theme-style">
        body { background: linear-gradient(135deg, #0f4c81 0%, #1b262c 100%) !important; }
    </style>
    <script>
        (function() {
            let savedTheme = localStorage.getItem('cfg_theme') || 'tech-blue';
            let bgCode = "linear-gradient(135deg, #0f4c81 0%, #1b262c 100%)";
            if (savedTheme === 'eco-green') bgCode = "linear-gradient(135deg, #2e7d32 0%, #a5d6a7 100%)";
            if (savedTheme === 'modern-gray') bgCode = "linear-gradient(135deg, #e9ecef 0%, #ced4da 100%)";
            let styleEl = document.getElementById('instant-theme-style');
            if(styleEl) styleEl.innerHTML = `body { background: ${bgCode} !important; }`;
            document.documentElement.className = savedTheme;
        })();
    </script>
    
    <meta name="description" id="metaDesc" content="XENOW.VN - Dịch vụ di chuyển tiết kiệm, đặt xe 4-7 chỗ liên tỉnh an toàn, nhanh chóng, phục vụ 24/7. Hotline/Zalo tư vấn nhanh: 0917 918 586.">
    <meta name="robots" content="index, follow">
    <link rel="canonical" href="https://xenow.vn/">

    <script src="https://www.gstatic.com/firebasejs/9.23.0/firebase-app-compat.js"></script>
    <script src="https://www.gstatic.com/firebasejs/9.23.0/firebase-database-compat.js"></script>
    <script src="https://cdn.jsdelivr.net/npm/marked/marked.min.js"></script>
    <link href="https://cdn.jsdelivr.net/npm/quill@2.0.2/dist/quill.snow.css" rel="stylesheet">
    <script src="https://cdn.jsdelivr.net/npm/quill@2.0.2/dist/quill.js"></script>

    <style>
        body {
            font-family: Arial, sans-serif;
            transition: background 0.4s ease;
            min-height: 100vh;
            margin: 0;
            padding: 8px 8px 60px 8px;
            color: #333;
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: flex-start;
        }
        body.tech-blue { background: linear-gradient(135deg, #0f4c81 0%, #1b262c 100%) !important; }
        body.eco-green { background: linear-gradient(135deg, #2e7d32 0%, #a5d6a7 100%) !important; }
        body.modern-gray { background: linear-gradient(135deg, #e9ecef 0%, #ced4da 100%) !important; }

        .container {
            max-width: 480px;
            width: 100%;
            background: #ffffff;
            padding: 12px 15px;
            border-radius: 12px;
            box-shadow: 0 5px 25px rgba(0,0,0,0.2);
            position: relative;
            margin-bottom: 8px;
            box-sizing: border-box;
            margin-top: 10px;
        }
        .welcome-banner {
            background: #fff8e1;
            color: #b78103;
            text-align: center;
            font-size: 12px;
            font-weight: bold;
            padding: 6px 8px;
            border-radius: 6px;
            margin-bottom: 10px;
            border: 1px dashed #ffeeba;
        }

        .hero-image-box {
            width: 100%;
            border-radius: 8px;
            overflow: hidden;
            margin-bottom: 10px;
            box-shadow: 0 4px 12px rgba(0,0,0,0.15);
            border: 1px solid #e0e0e0;
            position: relative;
            background: #000;
        }
        .slider-container {
            position: relative;
            width: 100%;
            height: 220px;
        }
        .slide-item {
            position: absolute;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            opacity: 0;
            transition: opacity 0.8s ease-in-out;
            display: flex;
            align-items: center;
            justify-content: center;
        }
        .slide-item.active {
            opacity: 1;
            z-index: 2;
        }
        .slide-item img {
            width: 100%;
            height: 100%;
            object-fit: cover;
            display: block;
        }
        .slide-caption {
            position: absolute;
            bottom: 0;
            left: 0;
            width: 100%;
            background: linear-gradient(to top, rgba(0,0,0,0.85) 0%, rgba(0,0,0,0.4) 60%, transparent 100%);
            color: #ffffff;
            text-align: center;
            font-size: 11px;
            font-weight: bold;
            padding: 16px 8px 18px 8px;
            box-sizing: border-box;
            z-index: 5;
            letter-spacing: 0.3px;
            text-shadow: 0 1px 3px rgba(0,0,0,0.8);
        }
        .slider-dots {
            position: absolute;
            bottom: 6px;
            left: 50%;
            transform: translateX(-50%);
            display: flex;
            gap: 5px;
            z-index: 10;
        }
        .dot {
            width: 6px;
            height: 6px;
            border-radius: 50%;
            background: rgba(255, 255, 255, 0.5);
            cursor: pointer;
            transition: background 0.3s, width 0.3s;
        }
        .dot.active {
            background: #ff9800;
            width: 18px;
            border-radius: 4px;
        }

        h2 {
            text-align: center;
            color: #0066cc;
            font-size: 17px;
            margin: 0 0 2px 0;
            cursor: pointer;
            user-select: none;
        }
        .subtitle {
            text-align: center;
            font-size: 13px;
            color: #444;
            font-weight: bold;
            margin-bottom: 8px;
        }

        .features-area {
            margin-bottom: 10px;
            padding: 7px 4px;
            text-align: center;
            font-size: 11px;
            color: #008000;
            font-weight: 600;
            background: #f4f9f4;
            border-radius: 6px;
            border: 1px solid #d4edda;
            display: block;
            width: 100%;
            box-sizing: border-box;
        }

        .admin-panel {
            display: none;
            background: #fff3cd;
            border: 1px solid #ffeeba;
            padding: 10px;
            border-radius: 8px;
            margin-bottom: 10px;
            max-height: 540px;
            overflow-y: auto;
        }
        .admin-panel h4 { margin: 0 0 6px 0; font-size: 12px; color: #856404; }
        .admin-panel label.admin-field-label {
            display: block;
            font-size: 11px;
            font-weight: bold;
            color: #5c4503;
            margin-bottom: 2px;
        }
        .admin-panel input, .admin-panel select, .admin-panel textarea {
            padding: 6px; font-size: 12px; margin-bottom: 6px; width: 100%;
            box-sizing: border-box; border: 1px solid #ccc; border-radius: 5px; background: #fff;
        }
        .admin-tab-bar {
            display: flex;
            gap: 6px;
            margin-bottom: 8px;
        }
        .admin-tab-btn {
            flex: 1;
            padding: 7px 6px;
            font-size: 11px;
            font-weight: bold;
            border: 1px solid #d6c288;
            border-radius: 5px;
            cursor: pointer;
            background: #fff8db;
            color: #5c4503;
        }
        .admin-tab-btn.active {
            background: #0066cc;
            color: #fff;
            border-color: #0066cc;
        }
        .cms-box-in-admin {
            background: #ffffff;
            border: 1px solid #e0c989;
            border-radius: 6px;
            padding: 8px;
            margin-bottom: 8px;
        }
        .cms-action-row {
            display: flex;
            gap: 5px;
            flex-wrap: wrap;
            margin-bottom: 6px;
        }
        .cms-btn {
            border: none;
            border-radius: 5px;
            padding: 6px 8px;
            font-size: 11px;
            font-weight: bold;
            color: #fff;
            cursor: pointer;
        }
        .cms-status-line {
            font-size: 11px;
            color: #0056b3;
            font-weight: bold;
            margin-bottom: 6px;
            line-height: 1.35;
        }
        .cms-post-item {
            display: flex;
            justify-content: space-between;
            align-items: center;
            gap: 6px;
            padding: 5px 6px;
            border-bottom: 1px solid #eee;
            font-size: 11px;
        }
        .cms-post-item:last-child { border-bottom: none; }
        .cms-post-title {
            overflow: hidden;
            text-overflow: ellipsis;
            white-space: nowrap;
            font-weight: bold;
            color: #333;
        }
        .cms-item-btns {
            display: flex;
            gap: 4px;
            flex-shrink: 0;
        }
        .cms-mini-btn {
            border: none;
            border-radius: 4px;
            padding: 2px 6px;
            font-size: 10px;
            font-weight: bold;
            color: #fff;
            cursor: pointer;
        }
        #idxQuillWrap .ql-toolbar.ql-snow {
            background: #f1f5f9;
            border-radius: 5px 5px 0 0;
            padding: 4px;
        }
        #idxQuillWrap .ql-container.ql-snow {
            background: #fff;
            color: #222;
            border-radius: 0 0 5px 5px;
            min-height: 130px;
            font-size: 12px;
            margin-bottom: 6px;
        }

        .theme-buttons { display: flex; gap: 5px; margin-bottom: 8px; }
        .theme-btn {
            flex: 1; padding: 6px 3px; font-size: 10px; font-weight: bold;
            border: 2px solid #ccc; border-radius: 5px; cursor: pointer; text-align: center;
        }
        .theme-btn.active { border-color: #d9534f; box-shadow: 0 0 4px rgba(217, 83, 79, 0.5); }
        .btn-blue { background: #0f4c81; color: white; }
        .btn-green { background: #2e7d32; color: white; }
        .btn-gray { background: #ced4da; color: #333; }
        .btn-save-admin {
            background: #856404; color: white; border: none; padding: 8px;
            border-radius: 4px; cursor: pointer; font-size: 12px; width: 100%; font-weight: bold;
            margin-top: 5px;
        }
        .db-status {
            font-size: 10px; padding: 4px 6px; border-radius: 4px; margin-bottom: 8px; text-align: center; font-weight: bold;
        }
        .db-status.online { background: #d4edda; color: #155724; border: 1px solid #c3e6cb; }
        .db-status.offline { background: #f8d7da; color: #721c24; border: 1px solid #f5c6cb; }
        .divider { border-top: 1px dashed #d6c288; margin: 8px 0; }
        .form-group { margin-bottom: 8px; }
        label { display: block; font-weight: bold; margin-bottom: 2px; font-size: 12px; color: #333; }
        
        .map-icon-svg { width: 16px; height: 16px; flex-shrink: 0; }

        input, select {
            width: 100%; padding: 7px 8px; box-sizing: border-box;
            border: 1px solid #ccc; border-radius: 6px; font-size: 13px; outline: none; background: #fff;
        }
        input:focus, select:focus { border-color: #0066cc; }
        .datetime-row { display: flex; gap: 8px; }
        .datetime-row .form-group { flex: 1; margin-bottom: 0; }

        .price-box {
            background: #eef6fc; padding: 8px 10px; border-radius: 6px;
            text-align: center; margin-bottom: 10px; border: 1px dashed #bce8f1; margin-top: 8px;
        }
        .price-box p { margin: 0; font-size: 11px; color: #555; font-weight: bold; }
        .price-box h3 { margin: 2px 0 0 0; color: #d9534f; font-size: 20px; }
        .price-note { font-size: 10px; color: #666; margin-top: 4px; font-style: italic; line-height: 1.3; }
        
        .btn-zalo {
            display: block; background: linear-gradient(135deg, #0068ff, #004ecc); color: white; border: none;
            width: 100%; padding: 11px; font-size: 14px; font-weight: bold; border-radius: 8px;
            cursor: pointer; text-align: center; text-decoration: none; box-sizing: border-box;
            box-shadow: 0 4px 10px rgba(0, 104, 255, 0.3); transition: transform 0.2s;
        }
        .btn-zalo:hover { transform: translateY(-1px); }

        .success-box {
            display: none; background: #f0fdf4; border: 2px solid #22c55e; border-radius: 10px;
            padding: 16px 14px; text-align: center; margin: 10px 0;
        }
        .success-box h3 { color: #15803d; font-size: 16px; margin: 0 0 6px 0; }
        .success-box p { font-size: 12.5px; color: #374151; margin: 0 0 12px 0; line-height: 1.45; }
        .success-actions { display: flex; flex-direction: column; gap: 8px; }
        .btn-call-direct {
            display: block; background: #e53935; color: white; padding: 10px; font-size: 13.5px;
            font-weight: bold; border-radius: 8px; text-decoration: none; box-shadow: 0 3px 8px rgba(229, 57, 53, 0.3);
        }
        .btn-rebook {
            background: transparent; border: 1px solid #9ca3af; color: #4b5563; padding: 7px;
            font-size: 12px; border-radius: 6px; cursor: pointer; margin-top: 4px;
        }

        .testimonials-section { margin-top: 14px; margin-bottom: 10px; }
        .section-title {
            font-size: 12px; font-weight: bold; color: #0066cc; margin-bottom: 6px;
            display: flex; justify-content: space-between; align-items: center;
        }
        .testimonial-box {
            background: #f8f9fa; border: 1px solid #e9ecef; border-radius: 8px; padding: 8px 10px;
            margin-bottom: 6px; font-size: 11px; color: #555; position: relative;
        }
        .testimonial-stars { color: #f39c12; font-size: 12px; margin-bottom: 2px; }
        .testimonial-text { font-style: italic; margin: 0 0 4px 0; line-height: 1.4; color: #444; }
        .testimonial-author { font-weight: bold; color: #0066cc; text-align: right; margin: 0; }
        
        .btn-open-review {
            background: #ff9800; color: white; border: none; padding: 4px 8px; font-size: 10px;
            font-weight: bold; border-radius: 4px; cursor: pointer; text-decoration: none;
        }
        
        .review-modal {
            display: none; position: fixed; top: 0; left: 0; width: 100%; height: 100%;
            background: rgba(0,0,0,0.6); z-index: 10001; align-items: center; justify-content: center; padding: 15px; box-sizing: border-box;
        }
        .review-modal-content {
            background: #fff; max-width: 400px; width: 100%; padding: 15px; border-radius: 10px;
            box-shadow: 0 5px 25px rgba(0,0,0,0.3); position: relative; font-size: 12px;
        }
        .star-rating-select {
            display: flex; gap: 6px; font-size: 20px; cursor: pointer; justify-content: center; margin-bottom: 8px; color: #ccc;
        }
        .star-rating-select span.selected { color: #f39c12; }

        .seo-info-modal {
            display: none; position: fixed; top: 0; left: 0; width: 100%; height: 100%;
            background: rgba(0,0,0,0.75); z-index: 10000; align-items: center; justify-content: center; padding: 10px; box-sizing: border-box;
        }
        .seo-modal-content {
            background: #fff; width: 100% !important; max-width: 720px !important; height: 92vh !important;
            max-height: 92vh !important; overflow-y: auto; padding: 40px 18px 25px 18px; border-radius: 12px;
            box-shadow: 0 10px 30px rgba(0,0,0,0.3); position: relative; font-size: 14px; color: #333; line-height: 1.65;
            box-sizing: border-box; margin: auto;
        }
        .close-modal-btn {
            position: absolute; top: 10px; right: 10px; background: #e53935; color: white; border: none;
            width: 34px; height: 34px; border-radius: 50%; font-weight: bold; cursor: pointer; font-size: 16px; z-index: 99999;
            box-shadow: 0 2px 8px rgba(0,0,0,0.2); display: flex; align-items: center; justify-content: center;
        }
        .close-modal-btn.book-now-mode {
            background: linear-gradient(135deg, #ff9800, #f57c00) !important; width: auto !important; height: auto !important;
            padding: 7px 14px !important; border-radius: 18px !important; font-size: 12px !important; font-weight: bold !important;
            box-shadow: 0 3px 10px rgba(255, 152, 0, 0.4) !important; text-transform: uppercase; letter-spacing: 0.5px;
            animation: soft-pulse 2s infinite;
        }
        @keyframes soft-pulse {
            0% { transform: scale(1); } 50% { transform: scale(1.06); } 100% { transform: scale(1); }
        }

        .intro-article-box { margin-bottom: 15px; padding-bottom: 12px; border-bottom: 1px dashed #ccc; }
        
        .see-more-row { display: flex; justify-content: flex-end; margin-top: 15px; }
        .see-more-btn {
            background: #0066cc; color: white; border: none; padding: 8px 14px; font-size: 12px;
            font-weight: bold; border-radius: 6px; cursor: pointer; text-decoration: none;
        }
        .see-more-btn:hover { background: #004d99; }

        .posts-list-view { display: none; }
        .back-to-intro-btn {
            background: #6c757d; color: white; border: none; padding: 6px 12px; border-radius: 6px;
            font-size: 12px; font-weight: bold; cursor: pointer; margin-bottom: 12px;
        }
        .posts-grid { display: flex; flex-direction: column; gap: 8px; }
        .post-card {
            background: #fdfdfd; border: 1px solid #e0e0e0; border-radius: 8px; padding: 8px;
            cursor: pointer; display: flex; gap: 10px; align-items: center; transition: 0.2s; position: relative;
        }
        .post-card:hover { border-color: #0066cc; background: #f0f7ff; }
        .pinned-badge { position: absolute; top: 4px; right: 8px; font-size: 13px; }
        .post-card img { width: 60px; height: 60px; object-fit: cover; border-radius: 6px; flex-shrink: 0; background: #eee; }
        .post-info h4 { font-size: 12.5px; color: #0066cc; margin: 0 0 3px 0; padding-right: 30px; line-height: 1.35; }
        .post-info p { font-size: 11.5px; color: #666; margin: 0; display: -webkit-box; -webkit-line-clamp: 2; -webkit-box-orient: vertical; overflow: hidden; line-height: 1.3; }

        .pagination { display: flex; justify-content: center; gap: 6px; margin-top: 15px; }
        .page-num {
            padding: 5px 10px; font-size: 12px; font-weight: bold; border: 1px solid #ccc;
            background: #fff; cursor: pointer; border-radius: 6px; color: #333;
        }
        .page-num.active { background: #0066cc; color: white; border-color: #0066cc; }

        /* CLEAN_POST_STYLE_START */
        .single-post-view { display: none; }
        .back-to-list-btn { background: #6c757d; color: white; border: none; padding: 6px 12px; border-radius: 6px; cursor: pointer; font-size: 12px; margin-bottom: 15px; font-weight: bold; }

        #detailContent img {
            width: 100% !important; max-width: 100% !important; max-height: 420px !important; object-fit: cover;
            border-radius: 8px; margin: 15px 0 !important; display: block !important; box-shadow: 0 3px 10px rgba(0,0,0,0.12); box-sizing: border-box;
        }

        .article-video-box {
            margin-top: 20px; margin-bottom: 15px; width: 100%; border-radius: 8px; overflow: hidden;
            box-shadow: 0 3px 10px rgba(0,0,0,0.1); background: #000;
        }
        .article-video-box iframe { width: 100%; height: 380px; border: none; display: block; }
        @media(min-width: 500px) { .article-video-box iframe { height: 420px; } }

        .article-brand-footer {
            margin-top: 20px; margin-bottom: 5px; padding: 15px; background: #f8f9fa; border: 1px solid #e0e0e0;
            border-left: 4px solid #0066cc; border-radius: 8px; font-size: 13px; line-height: 1.6; color: #333;
        }
        .article-brand-footer .abf-title { font-weight: bold; color: #0066cc; font-size: 14px; margin-bottom: 6px; text-transform: uppercase; }
        .article-brand-footer p { margin: 4px 0; }
        /* CLEAN_POST_STYLE_END */

        .site-footer {
            max-width: 480px; width: 100%; background: rgba(255, 255, 255, 0.95); padding: 12px 15px;
            border-radius: 8px; box-shadow: 0 3px 10px rgba(0,0,0,0.1); text-align: center; font-size: 11px; color: #555;
            box-sizing: border-box; line-height: 1.4; margin-bottom: 20px;
        }
        .site-footer p { margin: 2px 0; }
        .site-footer .brand-title { font-weight: bold; color: #0066cc; font-size: 12px; }
        
        .social-icons-row { display: flex; justify-content: center; align-items: center; gap: 14px; margin-top: 12px; margin-bottom: 4px; }
        .social-icon-btn {
            width: 36px; height: 36px; border-radius: 50%; display: flex; align-items: center; justify-content: center;
            text-decoration: none; transition: transform 0.2s ease, box-shadow 0.2s ease; box-shadow: 0 2px 6px rgba(0,0,0,0.12);
        }
        .social-icon-btn:hover { transform: translateY(-2px); box-shadow: 0 4px 10px rgba(0,0,0,0.2); }
        .social-icon-btn svg { width: 18px; height: 18px; fill: white; }
        .btn-fb { background: #1877f2; }
        .btn-yt { background: #ff0000; }
        .btn-tt { background: #000000; }

        .floating-container {
            position: fixed; bottom: 20px; right: 20px; z-index: 9999;
            display: flex; flex-direction: column; align-items: flex-end;
        }
        .main-trigger-btn {
            width: 50px; height: 50px; border-radius: 50%;
            background: linear-gradient(135deg, #ff9800, #f57c00); color: white; border: none;
            display: flex; align-items: center; justify-content: center; font-size: 22px;
            cursor: pointer; box-shadow: 0 4px 12px rgba(0,0,0,0.3); outline: none;
            position: relative; z-index: 2; transition: transform 0.3s ease, background 0.3s ease;
        }
        .main-trigger-btn::after {
            content: ''; position: absolute; width: 100%; height: 100%; border-radius: 50%;
            background: rgba(255, 152, 0, 0.5); z-index: -1;
            animation: pulse-wave 1.8s infinite cubic-bezier(0.215, 0.61, 0.355, 1);
        }
        @keyframes pulse-wave {
            0% { transform: scale(1); opacity: 0.9; }
            100% { transform: scale(1.7); opacity: 0; }
        }

        .sub-buttons-group {
            display: flex; flex-direction: column; gap: 8px; margin-bottom: 10px;
            opacity: 0; visibility: hidden; transform: translateY(15px) scale(0.8);
            transition: all 0.3s cubic-bezier(0.175, 0.885, 0.32, 1.275);
        }
        .floating-container.active .sub-buttons-group { opacity: 1; visibility: visible; transform: translateY(0) scale(1); }
        .floating-container.active .main-trigger-btn { background: linear-gradient(135deg, #e53935, #c62828); transform: rotate(45deg); }
        .floating-container.active .main-trigger-btn::after { display: none; }

        .float-btn {
            width: 44px; height: 44px; border-radius: 50%; display: flex;
            align-items: center; justify-content: center; color: white; text-decoration: none; font-size: 19px;
            box-shadow: 0 3px 8px rgba(0,0,0,0.3); border: none; cursor: pointer;
        }
        .float-call { background-color: #e53935; }
        .float-zalo { background-color: #0068ff; }
        .float-intro { background-color: #007bff; font-size: 18px; }
        .float-posts { background-color: #28a745; font-size: 17px; }

        @keyframes starPulse {
            0% { transform: scale(1); filter: drop-shadow(0 0 2px rgba(255, 215, 0, 0.6)); }
            50% { transform: scale(1.15); filter: drop-shadow(0 0 10px rgba(255, 255, 255, 0.95)); }
            100% { transform: scale(1); filter: drop-shadow(0 0 2px rgba(255, 215, 0, 0.6)); }
        }
        .ai-star-icon { width: 26px; height: 26px; fill: #ffffff; animation: starPulse 2.2s infinite ease-in-out; }

        .snowflake {
            position: fixed; top: -10px; color: #ffffff; font-size: 1em; font-family: Arial, sans-serif;
            text-shadow: 0 0 5px rgba(255, 255, 255, 0.8); user-select: none; z-index: 9999; pointer-events: none;
            animation-name: snowflakes-fall, snowflakes-shake; animation-duration: 10s, 3s;
            animation-timing-function: linear, ease-in-out; animation-iteration-count: infinite, infinite;
        }
        @keyframes snowflakes-fall { 0% { top: -10px; } 100% { top: 100vh; } }
        @keyframes snowflakes-shake { 0%, 100% { transform: translateX(0); } 50% { transform: translateX(30px); } }
    </style>
</head>
<body>

<div class="container" onclick="event.stopPropagation()">
    <div class="welcome-banner" id="welcomeBannerText">
        🌟 Xin kính chào Quý khách! Rất hân hạnh được phục vụ.
    </div>

    <div class="hero-image-box">
        <div class="slider-container" id="heroSlider">
            <div class="slide-item active">
                <img id="slideImg1" src="https://i.ibb.co/Y4VSV1W9/ezgif-resized.jpg" alt="Xe 7 Chỗ Suzuki XL7 Hybrid Sang Trọng & Êm Ái">
                <div class="slide-caption" id="caption1">✨ Xe 7 Chỗ Suzuki XL7 Hybrid Sang Trọng & Êm Ái</div>
            </div>
            <div class="slide-item">
                <img id="slideImg2" src="https://images.unsplash.com/photo-1563720223185-11003d516935?auto=format&fit=crop&w=800&q=80" alt="Không Gian Nội Thất Rộng Rãi">
                <div class="slide-caption" id="caption2">🌿 Không Gian Nội Thất Rộng Rãi, Sạch Sớm & Thải Mái Cho Gia Đình</div>
            </div>
            <div class="slide-item">
                <img id="slideImg3" src="https://images.unsplash.com/photo-1506015391300-4802dc74de2e?auto=format&fit=crop&w=800&q=80" alt="Đưa Đón Sân Bay & Đi Tỉnh">
                <div class="slide-caption" id="caption3">🛡️ Đưa Đón Sân Bay & Đi Tỉnh Trọn Gói - Không Lo Hủy Chuyến</div>
            </div>
            <div class="slide-item">
                <img id="slideImg4" src="https://images.unsplash.com/photo-1544620347-c4fd4a3d5957?auto=format&fit=crop&w=800&q=80" alt="Ưu Đãi Gói Du Lịch">
                <div class="slide-caption" id="caption4">💰 Ưu Đãi Gói Du Lịch 2 Ngày 1 Đêm Siêu Tiết Kiệm</div>
            </div>
            <div class="slide-item">
                <img id="slideImg5" src="https://images.unsplash.com/photo-1533473359331-0135ef1b58bf?auto=format&fit=crop&w=800&q=80" alt="Đặt Xe Nhanh Trực Tiếp">
                <div class="slide-caption" id="caption5">📞 Đặt Xe Nhanh Trực Tiếp Cùng Bác Tài: 0917 918 586</div>
            </div>
            <div class="slider-dots" id="sliderDots">
                <span class="dot active" onclick="currentSlide(0)"></span>
                <span class="dot" onclick="currentSlide(1)"></span>
                <span class="dot" onclick="currentSlide(2)"></span>
                <span class="dot" onclick="currentSlide(3)"></span>
                <span class="dot" onclick="currentSlide(4)"></span>
            </div>
        </div>
    </div>

    <h2 ondblclick="toggleAdmin()">🚗 DỊCH VỤ DI CHUYỂN TIẾT KIỆM</h2>
    <div class="subtitle">Xe 4 và 7 Chỗ Đời Mới</div>
    
    <marquee class="features-area" id="marqueeText" scrollamount="4">
        🛡️ An toàn &nbsp;|&nbsp; ✨ Xe thơm sạch &nbsp;|&nbsp; 💰 Tiết kiệm 30% &nbsp;|&nbsp; ⏰ Đúng giờ 24/7
    </marquee>

    <div id="adminPanel" class="admin-panel">
        <div id="dbStatusBadge" class="db-status offline">⚡ Trạng thái: Đang kết nối Cơ sở dữ liệu đám mây...</div>

        <div class="admin-tab-bar">
            <button type="button" id="adminTabBtnPost" class="admin-tab-btn active" onclick="switchAdminSubTab('post')">✍️ Tạo Bài Viết</button>
            <button type="button" id="adminTabBtnConfig" class="admin-tab-btn" onclick="switchAdminSubTab('config')">⚙️ Cấu Hình & Giá</button>
        </div>

        <div id="adminSubTabPost" class="cms-box-in-admin">
            <div id="cmsAdminStatus" class="cms-status-line">Đang chuẩn bị danh sách bài viết...</div>

            <input type="hidden" id="cmsEditId" value="">
            <input type="hidden" id="cmsEditDate" value="">

            <label class="admin-field-label">Tiêu đề bài viết</label>
            <input type="text" id="cmsPostTitle" oninput="cmsAutoSlugFromTitle()" placeholder="Ví dụ: Thuê Xe 7 Chỗ Sài Gòn Đi Vũng Tàu Trọn Gói">

            <label class="admin-field-label">Đường dẫn URL (Slug)</label>
            <input type="text" id="cmsPostSlug" placeholder="thue-xe-7-cho-sai-gon-di-vung-tau-tron-goi">

            <label class="admin-field-label">Ảnh đại diện (URL hoặc chọn ảnh)</label>
            <div style="display:flex; gap:5px; align-items:center;">
                <input type="text" id="cmsPostImage" oninput="cmsCleanImageField(this)" placeholder="https://..." style="margin-bottom:6px;">
                <button type="button" class="cms-btn" style="background:#475569; margin-bottom:6px; flex-shrink:0;" onclick="document.getElementById('cmsThumbFile').click()">📁 Ảnh</button>
                <input type="file" id="cmsThumbFile" accept="image/*" style="display:none;" onchange="cmsCompressThumbFile(this)">
            </div>

            <label class="admin-field-label">Link Video YouTube</label>
            <input type="text" id="cmsPostVideo" placeholder="https://youtu.be/... hoặc https://www.youtube.com/watch?v=... hoặc /shorts/...">

            <label class="admin-field-label">Mô tả ngắn</label>
            <input type="text" id="cmsPostDesc" placeholder="Tóm tắt ngắn gọn nội dung bài viết...">

            <label class="admin-field-label">Nội dung bài viết</label>
            <div class="cms-action-row">
                <button type="button" class="cms-mini-btn" style="background:#0284c7;" onclick="cmsInsertImageUrl()">🔗 Chèn Link Ảnh</button>
                <button type="button" class="cms-mini-btn" style="background:#059669;" onclick="document.getElementById('cmsBodyImgFile').click()">📁 Chèn Ảnh Máy</button>
                <input type="file" id="cmsBodyImgFile" accept="image/*" style="display:none;" onchange="cmsInsertCompressedBodyImage(this)">
            </div>
            <div id="idxQuillWrap">
                <div id="cmsQuillEditor"></div>
            </div>

            <label style="display:flex; align-items:center; gap:6px; font-size:11px; font-weight:bold; color:#856404; margin-bottom:6px;">
                <input type="checkbox" id="cmsPostFeatured" style="width:auto; margin:0;"> Ghim bài viết này lên đầu
            </label>

            <div style="display:flex; gap:6px;">
                <button type="button" class="cms-btn" style="flex:2; background:#0066cc; padding:8px;" onclick="savePostInAdmin()">💾 Lưu Bài Viết</button>
                <button type="button" class="cms-btn" style="flex:1; background:#6c757d; padding:8px;" onclick="resetPostFormInAdmin()">Làm Mới</button>
            </div>

            <div class="divider"></div>
            <div style="font-size:11px; font-weight:bold; color:#0066cc; margin-bottom:4px;">📝 Danh sách bài hiện tại (<span id="cmsPostCount">0</span>)</div>
            <div id="cmsAdminPostsList" style="max-height:160px; overflow-y:auto;"></div>
        </div>

        <div id="adminSubTabConfig" style="display:none;">
            <h4>🎨 Giao diện & Màu nền</h4>
            <div class="theme-buttons">
                <button type="button" class="theme-btn btn-blue" onclick="selectTheme('tech-blue')">Xanh Dương</button>
                <button type="button" class="theme-btn btn-green" onclick="selectTheme('eco-green')">Xanh Ngọc</button>
                <button type="button" class="theme-btn btn-gray" onclick="selectTheme('modern-gray')">Xám Khói</button>
            </div>
            <input type="hidden" id="selectedThemeValue" value="tech-blue">

            <div class="divider"></div>
            <h4>❄️ Hiệu ứng Tuyết Rơi Mùa Đông</h4>
            <div class="form-group" style="margin-bottom: 6px;">
                <select id="adminSnowEffect" style="font-weight: bold; color: #0066cc;">
                    <option value="off">Tắt hiệu ứng tuyết rơi</option>
                    <option value="on">Bật hiệu ứng tuyết rơi ❄️</option>
                </select>
            </div>

            <div class="divider"></div>
            <h4>🖼️ Cấu hình Link Ảnh & Thông Điệp 5 Slide</h4>
            <input type="text" id="adminImg1" value="https://i.ibb.co/Y4VSV1W9/ezgif-resized.jpg">
            <input type="text" id="adminCap1" value="✨ Xe 7 Chỗ Suzuki XL7 Hybrid Sang Trọng & Êm Ái">
            <input type="text" id="adminImg2" value="https://images.unsplash.com/photo-1563720223185-11003d516935?auto=format&fit=crop&w=800&q=80">
            <input type="text" id="adminCap2" value="🌿 Không Gian Nội Thất Rộng Rãi, Sạch Sớm & Thải Mái Cho Gia Đình">
            <input type="text" id="adminImg3" value="https://images.unsplash.com/photo-1506015391300-4802dc74de2e?auto=format&fit=crop&w=800&q=80">
            <input type="text" id="adminCap3" value="🛡️ Đưa Đón Sân Bay & Đi Tỉnh Trọn Gói - Không Lo Hủy Chuyến">
            <input type="text" id="adminImg4" value="https://images.unsplash.com/photo-1544620347-c4fd4a3d5957?auto=format&fit=crop&w=800&q=80">
            <input type="text" id="adminCap4" value="💰 Ưu Đãi Gói Du Lịch 2 Ngày 1 Đêm Siêu Tiết Kiệm">
            <input type="text" id="adminImg5" value="https://images.unsplash.com/photo-1533473359331-0135ef1b58bf?auto=format&fit=crop&w=800&q=80">
            <input type="text" id="adminCap5" value="📞 Đặt Xe Nhanh Trực Tiếp Cùng Bác Tài: 0917 918 586">

            <div class="divider"></div>
            <h4>📢 Cấu hình Chữ Chạy Phụ</h4>
            <input type="text" id="adminMarqueeText" value="🛡️ An toàn &nbsp;|&nbsp; ✨ Xe thơm sạch &nbsp;|&nbsp; 💰 Tiết kiệm 30% &nbsp;|&nbsp; ⏰ Đúng giờ 24/7">

            <div class="divider"></div>
            <h4>📞 Cấu hình Hotline & Giá cước</h4>
            <label class="admin-field-label">Số Hotline / Zalo</label>
            <input type="text" id="adminPhoneInput" value="0917918586">

            <label class="admin-field-label">Phí mở cửa / cước tối thiểu (VNĐ)</label>
            <input type="number" id="adminBaseFare" value="0" oninput="calculatePrice()">

            <label class="admin-field-label">Đơn giá 1 Km xe 7 chỗ (VNĐ)</label>
            <input type="number" id="adminRate7" value="15000" oninput="calculatePrice()">

            <label class="admin-field-label">Đơn giá 1 Km xe 4 chỗ (VNĐ)</label>
            <input type="number" id="adminRate4" value="12000" oninput="calculatePrice()">

            <label class="admin-field-label">Giảm giá lượt về - 2 chiều trong ngày (%)</label>
            <input type="number" id="adminDiscount" value="30" min="0" max="100" oninput="calculatePrice()">

            <label class="admin-field-label">Giảm giá lượt về - 1 đêm 2 ngày (%) [Mặc định 30]</label>
            <input type="number" id="adminDiscount1N2D" value="30" min="0" max="100" oninput="calculatePrice()">

            <label class="admin-field-label">Phí gói qua đêm - 1 đêm 2 ngày (VNĐ)</label>
            <input type="number" id="adminPackage1" value="1500000" oninput="calculatePrice()">

            <label class="admin-field-label">Giảm giá lượt về - 2 đêm 3 ngày (%) [Mặc định 30]</label>
            <input type="number" id="adminDiscount2N3D" value="30" min="0" max="100" oninput="calculatePrice()">

            <label class="admin-field-label">Phí gói qua đêm - 2 đêm 3 ngày (VNĐ)</label>
            <input type="number" id="adminPackage2" value="2700000" oninput="calculatePrice()">
            
            <div class="divider"></div>
            <h4>⚙️ Tùy chỉnh khác & Bảo mật</h4>
            <input type="password" id="adminNewPassword" placeholder="Mật khẩu mới (để trống nếu không đổi)">
            <button type="button" class="btn-save-admin" onclick="saveAdminConfig()">☁️ LƯU & ĐỒNG BỘ TỚI TẤT CẢ THIẾT BỊ</button>
        </div>
    </div>

    <form id="bookingForm">
        <div class="form-group">
            <label>Chọn loại xe</label>
            <select id="carType" onchange="calculatePrice()">
                <option value="7" selected>🚙 Xe 7 Chỗ (Suzuki XL7 Hybrid)</option>
                <option value="4">🚘 Xe 4 Chỗ</option>
            </select>
        </div>

        <div class="form-group">
            <label>Hình thức chuyến đi</label>
            <select id="tripType" onchange="calculatePrice()">
                <option value="1" selected>Một chiều (Đi 1 lượt)</option>
                <option value="2">Hai chiều trong ngày (Giảm 30% lượt về)</option>
                <option value="3">1 đêm 2 ngày</option>
                <option value="4">2 đêm 3 ngày</option>
            </select>
        </div>

        <div class="form-group">
            <label>Tên quý khách hàng</label>
            <input type="text" id="customerName" placeholder="Nhập tên của bạn" required>
        </div>

        <div class="form-group">
            <label>Số điện thoại liên hệ</label>
            <input type="tel" id="customerPhone" placeholder="Nhập số điện thoại" required>
        </div>

        <div class="form-group">
            <label for="pickupLocation" style="display: flex; align-items: center; gap: 6px;">
                <svg class="map-icon-svg" viewBox="0 0 24 24" fill="#28a745"><path d="M12 2C8.13 2 5 5.13 5 9c0 5.25 7 13 7 13s7-7.75 7-13c0-3.87-3.13-7-7-7zm0 9.5c-1.38 0-2.5-1.12-2.5-2.5s1.12-2.5 2.5-2.5 2.5 1.12 2.5 2.5-1.12 2.5-2.5 2.5z"/></svg>
                <span>Điểm đón (Xuất phát)</span>
            </label>
            <input type="text" id="pickupLocation" placeholder="Nhập địa chỉ đón" required>
        </div>

        <div class="form-group">
            <label for="dropoffLocation" style="display: flex; align-items: center; gap: 6px;">
                <svg class="map-icon-svg" viewBox="0 0 24 24" fill="#dc3545"><path d="M12 2C8.13 2 5 5.13 5 9c0 5.25 7 13 7 13s7-7.75 7-13c0-3.87-3.13-7-7-7zm0 9.5c-1.38 0-2.5-1.12-2.5-2.5s1.12-2.5 2.5-2.5 2.5 1.12 2.5 2.5-1.12 2.5-2.5 2.5z"/></svg>
                <span>Điểm đến (Nơi cần tới)</span>
            </label>
            <input type="text" id="dropoffLocation" placeholder="Nhập địa chỉ đến" required>
        </div>

        <div class="datetime-row">
            <div class="form-group"><label>Giờ đón</label><input type="text" id="pickupTime" required></div>
            <div class="form-group"><label>Ngày đi</label><input type="text" id="pickupDate" required></div>
        </div>

        <div class="form-group" style="margin-top: 8px;">
            <label>Gợi ý chọn tuyến đường nhanh (Tùy chọn)</label>
            <select id="quickRouteSelect" onchange="applyQuickRoute()" style="margin-bottom: 6px; background: #eef6fc; border-color: #0066cc; font-weight: bold; color: #0066cc;">
                <option value="">-- Chọn tuyến đường nhanh để tự nhảy Km --</option>
                <option value="100|Sài Gòn|Vũng Tàu">Sài Gòn ⇄ Vũng Tàu (~100 km)</option>
                <option value="165|Sài Gòn|Cần Thơ">Sài Gòn ⇄ Cần Thơ (~165 km)</option>
                <option value="140|Sài Gòn|Đồng Tháp">Sài Gòn ⇄ Đồng Tháp (~140 km)</option>
                <option value="190|Sài Gòn|An Giang">Sài Gòn ⇄ An Giang (~190 km)</option>
                <option value="200|Sài Gòn|Phan Thiết">Sài Gòn ⇄ Phan Thiết (~200 km)</option>
                <option value="90|Sài Gòn|Tây Ninh">Sài Gòn ⇄ Tây Ninh (~90 km)</option>
                <option value="40|Sài Gòn|Bình Dương">Sài Gòn ⇄ Bình Dương (~40 km)</option>
            </select>
        </div>

        <div class="form-group">
            <label id="distanceLabel">Quãng đường dự kiến (Km)</label>
            <input type="number" id="distance" placeholder="Nhập số Km dự kiến" min="0" step="0.1" required oninput="calculatePrice()">
        </div>

        <div class="price-box" id="priceBox">
            <p>DỰ KIẾN CƯỚC TRỌN GÓI:</p>
            <h3 id="totalPrice">0 VNĐ</h3>
            <div class="price-note" id="priceNote">* Giá cước áp dụng chiều đi/về tiêu chuẩn. Chưa bao gồm phí BOT.</div>
        </div>

        <button type="button" class="btn-zalo" onclick="submitBooking()">💬 GỬI YÊU CẦU ĐẶT XE QUA ZALO</button>

        <div class="privacy-note" style="display: flex; align-items: center; justify-content: center; gap: 6px; margin-top: 10px; font-size: 12.5px; color: #6c757d;">
            <svg style="width: 14px; height: 14px; fill: #28a745; flex-shrink: 0;" viewBox="0 0 24 24"><path d="M18 8h-1V6c0-2.76-2.24-5-5-5S7 3.24 7 6v2H6c-1.1 0-2 .9-2 2v10c0 1.1.9 2 2 2h12c1.1 0 2-.9 2-2V10c0-1.1-.9-2-2-2zm-6 9c-1.1 0-2-.9-2-2s.9-2 2-2 2 .9 2 2-.9 2-2 2zm3.1-9H8.9V6c0-1.71 1.39-3.1 3.1-3.1 1.71 0 3.1 1.39 3.1 3.1v2z"/></svg>
            <span>Thông tin quý khách được <strong>bảo mật tuyệt đối</strong>.</span>
        </div>
    </form>

    <div id="successBox" class="success-box">
        <h3>✅ Đã ghi nhận thông tin chuyến đi!</h3>
        <p>Hệ thống đang tự động mở <b>Zalo</b> kèm sẵn nội dung đặt xe. Nếu Zalo chưa tự bật lên, Quý khách bấm nút bên dưới:</p>
        <div class="success-actions">
            <a id="successZaloLink" href="#" target="_blank" class="btn-zalo">💬 MỞ ZALO GỬI TIN NHẮN NGAY</a>
            <a id="successCallLink" href="#" class="btn-call-direct">📞 GỌI TRỰC TIẾP BÁC TÀI</a>
            <button type="button" class="btn-rebook" onclick="resetBookingForm()">← Đặt thêm chuyến khác</button>
        </div>
    </div>

    <div style="max-width: 100%; margin: 14px 0 10px 0; padding: 12px 14px; background: #f8f9fa; border-radius: 10px; border: 1px solid #e0e0e0; box-sizing: border-box;">
      <div style="display: flex; align-items: center; background: #ffffff; border: 1px solid #dcdcdc; border-radius: 20px; padding: 8px 12px; margin-bottom: 8px;">
        <svg style="width: 16px; height: 16px; fill: #0066cc; margin-right: 8px; flex-shrink: 0;" viewBox="0 0 24 24"><path d="M15.5 14h-.79l-.28-.27C15.41 12.59 16 11.11 16 9.5 16 5.91 13.09 3 9.5 3S3 5.91 3 9.5 5.91 16 9.5 16c1.61 0 3.09-.59 4.23-1.57l.27.28v.79l5 4.99L20.49 19l-4.99-5zm-6 0C7.01 14 5 11.99 5 9.5S7.01 5 9.5 5 14 7.01 14 9.5 11.99 14 9.5 14z"/></svg>
        <span style="flex-grow: 1; color: #333333; font-size: 12.5px; font-weight: bold; white-space: nowrap; overflow: hidden; text-overflow: ellipsis;">Hôm nay bạn đi đâu? Xem bản đồ định vị...</span>
      </div>
      <p style="text-align: center; color: #777777; font-size: 11px; margin: 0 0 8px 0;">Tra cứu quãng đường (Km) trực tiếp trên bản đồ ghim tại xenow.vn</p>
      <div style="width: 100%; height: 180px; border-radius: 8px; overflow: hidden; border: 1px solid #cccccc;">
        <iframe src="https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d3918.4435777858694!2d106.721469!3d10.853922!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x3175276c12345678%3A0xabcdef123456789!2sOC8xQTE1IMSQxrDhu51uZyBT4buRIDksIEhp4buHcCBCw6xucCwgVGjhu6cgxJBjYywgSOG7kyBDaMOtIE1pbmgsIFZpZXRuYW0!5e0!3m2!1svi!2s!4v1700000000000!5m2!1svi!2s" width="100%" height="100%" style="border:0;" allowfullscreen="" loading="lazy"></iframe>
      </div>
    </div>

    <div class="testimonials-section">
        <div class="section-title">
            <span>⭐ Đánh giá từ khách hàng</span>
            <button type="button" class="btn-open-review" onclick="openReviewModal()">✍️ Viết đánh giá</button>
        </div>
        <div class="testimonial-box">
            <div class="testimonial-stars">⭐⭐⭐⭐⭐</div>
            <p class="testimonial-text">"Xe XL7 Hybrid chạy êm ru, anh tài xế nhiệt tình hỗ trợ vali tận nhà. Giá tốt hơn taxi công nghệ nhiều!"</p>
            <p class="testimonial-author">– Anh Minh (Khách đi Vũng Tàu)</p>
        </div>
        <div id="dynamicReviewsContainer"></div>
    </div>
</div>

<div id="reviewModal" class="review-modal" onclick="closeReviewModal()">
    <div class="review-modal-content" onclick="event.stopPropagation()">
        <button type="button" class="close-modal-btn" onclick="closeReviewModal()">✕</button>
        <h3 style="color: #0066cc; margin-top: 0; text-align: center; font-size: 14px;">✍️ Gửi Đánh Giá Của Bạn</h3>
        <div class="form-group">
            <label>Chọn số sao hài lòng:</label>
            <div class="star-rating-select" id="starRatingSelect">
                <span onclick="setRating(1)" class="selected">★</span>
                <span onclick="setRating(2)" class="selected">★</span>
                <span onclick="setRating(3)" class="selected">★</span>
                <span onclick="setRating(4)" class="selected">★</span>
                <span onclick="setRating(5)" class="selected">★</span>
            </div>
            <input type="hidden" id="selectedStarCount" value="5">
        </div>
        <div class="form-group"><label>Tên bạn:</label><input type="text" id="reviewAuthor" placeholder="" required></div>
        <div class="form-group"><label>Tuyến đường đi:</label><input type="text" id="reviewRoute" placeholder=""></div>
        <div class="form-group"><label>Nội dung nhận xét:</label><textarea id="reviewComment" rows="3" style="width:100%; font-size:12px; padding:6px; border:1px solid #ccc; border-radius:4px; box-sizing: border-box;" required></textarea></div>
        <button type="button" class="btn-zalo" onclick="submitReview()" style="padding: 8px; font-size: 12px; margin-top: 5px;">🚀 GỬI ĐÁNH GIÁ</button>
    </div>
</div>

<div id="seoInfoModal" class="seo-info-modal" onclick="closeSeoModal()">
    <div class="seo-modal-content" onclick="event.stopPropagation()">
        <button type="button" id="topCornerBtn" class="close-modal-btn" onclick="handleTopCornerClick()">✕</button>
        
        <div id="introArticleView" class="intro-article-box" style="font-family: 'Segoe UI', Roboto, Helvetica, Arial, sans-serif; line-height: 1.75; color: #2c3e50; padding: 10px 5px;">
            <h3 style="color: #0056b3; text-align: center; font-size: 20px; margin-bottom: 6px; text-transform: uppercase;">CHÀO MỪNG BẠN ĐẾN VỚI XENOW.VN</h3>
            <p style="text-align: center; color: #64748b; font-size: 13.5px; font-style: italic; margin-top: 0; margin-bottom: 22px; padding-bottom: 12px; border-bottom: 1px solid #e2e8f0;">Đôi lời tâm tình từ người cầm lái – Đặt xe gia đình trực tuyến, minh bạch và tận tâm</p>
            
            <p style="margin-bottom: 14px;"><b>Kính gửi Quý khách hàng và Quý gia đình.!</b></p>
            
            <p style="margin-bottom: 14px;">Giữa nhịp sống hối hả và dòng xe tấp nập ngoài kia, đôi khi điều chúng ta cần cho một chuyến đi không phải là sự phô trương, mà là sự yên tâm tuyệt đối trọn vẹn trên từng cây số.</p>
            
            <p style="margin-bottom: 14px;">Tôi là <b>Trần Hưng Thiên</b>, người trực tiếp cầm lái chiếc xe gia đình <b>XENOW.VN</b>. Khi viết những dòng này, tôi không nghĩ mình đang giới thiệu một dịch vụ, mà chỉ đơn giản là trải lòng với những người anh, người chị, cô bác đang tìm kiếm một người bạn đồng hành tin cậy cho những chuyến đi xa của gia đình.</p>
            
            <p style="margin-bottom: 14px;">Tôi hiểu rằng, đằng sau mỗi chuyến xe là một câu chuyện riêng: là chuyến về quê thăm lại đấng sinh thành sau nhiều tháng xa cách, là kỳ nghỉ cuối tuần sum vầy của vợ chồng con cái, hay chuyến đưa đón người thân ra sân bay trong những khung giờ sớm khuya. Người lớn tuổi cần sự êm ái, trẻ nhỏ cần không gian thoáng sạch để ngủ một giấc ngon lành, và hơn hết, ai cũng mong muốn có một người tài xế điềm đạm, đặt sự an toàn lên trên mọi sự vội vã.</p>
            
            <p style="margin-bottom: 14px;">Đó chính là lý do <b>XENOW.VN</b> được hình thành và giữ gìn bằng tất cả sự tử tế.</p>
            
            <p style="margin-bottom: 14px; padding: 12px 15px; background-color: #f8fafc; border-left: 3px solid #0056b3; border-radius: 0 6px 6px 0;">Đến với <b>XENOW.VN</b>, mọi thứ đều mộc mạc và chân thật: xe nhà chính chủ 7 chỗ rộng rãi, luôn sạch sẽ, thơm tho trước mỗi chuyến đi. Chúng tôi phục vụ chuyên biệt theo hình thức đặt xe trực tiếp trên website hoặc hợp đồng trọn gói đưa đón tận nơi — giúp gia đình mình hoàn toàn chủ động lộ trình và tận hưởng không gian riêng tư tuyệt đối. Đặc biệt, anh chị chỉ cần thao tác đặt xe là biết ngay giá trọn gói, minh bạch từ đầu, không lo phát sinh chi phí để thoải mái tận hưởng suốt hành trình.</p>
            
            <p style="margin-bottom: 14px;">Mỗi hành trình đi qua không chỉ là việc đưa anh chị đến nơi về đến chốn, mà còn là cơ hội để tôi được sẻ chia sự tận tâm và đổi lấy sự hài lòng từ nụ cười của Quý khách.</p>
            
            <p style="margin-bottom: 14px;">Nếu sắp tới gia đình mình có dịp cần xe đưa đón tận nơi, anh chị có thể đặt lịch trực tiếp trên website hoặc liên hệ trực tiếp bất cứ khi nào. Chúng tôi luôn ở đây, sẵn sàng hỗ trợ và đồng hành phục vụ gia đình mình trên mọi nẻo đường.</p>
            
            <div style="margin-top: 20px; margin-bottom: 22px; text-align: right;">
                <p style="margin: 0 0 4px 0; font-style: italic; color: #475569;">Trân trọng.!</p>
                <p style="margin: 0; font-weight: bold; color: #0056b3; font-size: 16px;">Trần Hưng Thiên – XENOW.VN</p>
                <p style="margin: 2px 0 0 0; font-size: 13px; font-style: italic; color: #64748b;">Đặt xe an toàn – Đi lại như người nhà.</p>
            </div>
            <div style="background-color: #f8fafc; border-left: 4px solid #0066cc; border-radius: 6px; padding: 11px 13px; margin-top: 14px; font-size: 12px; line-height: 1.5; color: #334155;">
                <p style="margin: 0 0 6px 0; font-weight: bold; color: #0066cc; font-size: 12.5px;">🚙 DỊCH VỤ DI CHUYỂN TIẾT KIỆM</p>
                <p style="margin: 0 0 4px 0;">📍 Địa chỉ: 8/1A5 Đ Số 9, P. Hiệp Bình, TP. HCM</p>
                <p style="margin: 0 0 4px 0;">✉️ Email: <a href="mailto:xenow.vn@gmail.com" style="color: #0066cc; text-decoration: none; font-weight: bold;">xenow.vn@gmail.com</a></p>
                <p style="margin: 0 0 4px 0;">🌐 Website: <a href="https://xenow.vn" target="_blank" style="color: #0066cc; text-decoration: none; font-weight: bold;">https://xenow.vn</a></p>
                <p style="margin: 0;">☎️ Hotline: <b>0917 918 586</b></p>
            </div>
            
            <div class="see-more-row" style="margin-top: 20px;">
                <button type="button" class="see-more-btn" onclick="switchToListPosts()">Xem thêm »</button>
            </div>
        </div>

        <div id="postsListView" class="posts-list-view">
            <button type="button" class="back-to-intro-btn" onclick="switchToIntro()">← Quay lại giới thiệu</button>
            <h3 style="color: #0066cc; font-size: 14px; margin: 0 0 12px 0;">📖 Tin Tức & Nhật Ký</h3>
            <div id="postsContainer" class="posts-grid"><p style="text-align: center; color: #777; font-size: 12px;">Đang tải danh sách bài viết...</p></div>
            <div id="paginationContainer" class="pagination"></div>
        </div>

        <!-- CLEAN_POST_LAYOUT_START -->
        <div id="singlePostView" class="single-post-view">
            <button type="button" class="back-to-list-btn" onclick="backToList()">← Quay lại danh sách</button>
            <h2 id="detailTitle" style="color: #0066cc; font-size: 16px; margin-top: 5px; text-align: center;"></h2>
            <p id="detailDate" style="font-size: 11px; color: #888; font-style: italic; margin-bottom: 12px; text-align: center;"></p>
            <div id="detailContent" style="font-size: 14px; line-height: 1.7;"></div>
            <div id="detailVideoContainer"></div>
            <div class="article-brand-footer">
                <div class="abf-title">🚙 DỊCH VỤ DI CHUYỂN TIẾT KIỆM</div>
                <p>📍 Địa chỉ: 8/1A5 Đ Số 9, P. Hiệp Bình, TP. HCM</p>
                <p>✉️ Email: <a href="mailto:xenow.vn@gmail.com" style="color: #0066cc; text-decoration: none; font-weight: bold;">xenow.vn@gmail.com</a></p>
                <p>🌐 Website: <a href="https://xenow.vn" target="_blank" style="color: #0066cc; text-decoration: none; font-weight: bold;">https://xenow.vn</a></p>
                <p>☎️ Hotline: <b>0917 918 586</b></p>
            </div>
        </div>
        <!-- CLEAN_POST_LAYOUT_END -->
    </div>
</div>
<style>
.btn-yt {
    animation: spinYoutube 6s linear infinite;
}
.btn-yt:hover {
    animation-play-state: paused;
}
@keyframes spinYoutube {
    0% { transform: rotate(0deg); }
    100% { transform: rotate(360deg); }
}
</style>
<footer class="site-footer">
    <p class="brand-title">🚙 DỊCH VỤ DI CHUYỂN TIẾT KIỆM</p>
    <p>📍 Địa chỉ: 8/1A5 Đ Số 9, P. Hiệp Bình, TP. HCM</p>
    <p>✉️ Email: <a href="mailto:xenow.vn@gmail.com" style="color: #0066cc; text-decoration: none; font-weight: bold;">xenow.vn@gmail.com</a></p>
    <p>🌐 Website: <a href="https://xenow.vn" target="_blank" style="color: #0066cc; text-decoration: none;">https://xenow.vn</a></p>
    <p>☎️ Hotline tư vấn nhanh: <b id="mainHotlineText">0917 918 586</b></p>
    <div class="social-icons-row">
        <a href="https://www.facebook.com/share/r/1KQv2twUNq/" target="_blank" class="social-icon-btn btn-fb"><svg viewBox="0 0 24 24"><path d="M24 12.073c0-6.627-5.373-12-12-12s-12 5.373-12 12c0 5.99 4.388 10.954 10.125 11.854v-8.385H7.078v-3.47h3.047V9.43c0-3.007 1.792-4.669 4.533-4.669 1.312 0 2.686.235 2.686.235v2.953H15.83c-1.491 0-1.956.925-1.956 1.874v2.25h3.328l-.532 3.47h-2.796v8.385C19.612 23.027 24 18.062 24 12.073z"/></svg></a>
        <a href="https://youtube.com" target="_blank" class="social-icon-btn btn-yt"><svg viewBox="0 0 24 24"><path d="M23.498 6.186a3.016 3.016 0 0 0-2.122-2.136C19.505 3.545 12 3.545 12 3.545s-7.505 0-9.377.505A3.017 3.017 0 0 0 .502 6.186C0 8.07 0 12 0 12s0 3.93.502 5.814a3.016 3.016 0 0 0 2.122 2.136c1.871.505 9.376.505 9.376.505s7.505 0 9.377-.505a3.015 3.015 0 0 0 2.122-2.136C24 15.93 24 12 24 12s0-3.93-.502-5.814zM9.545 15.568V8.432L15.818 12l-6.273 3.568z"/></svg></a>
        <a href="https://tiktok.com" target="_blank" class="social-icon-btn btn-tt"><svg viewBox="0 0 24 24"><path d="M19.59 6.69a4.83 4.83 0 0 1-3.77-4.25V2h-3.45v13.67a2.89 2.89 0 0 1-5.2 1.74 2.89 2.89 0 0 1 2.31-4.64 2.93 2.93 0 0 1 .88.13V9.4a6.84 6.84 0 0 0-1-.05A6.33 6.33 0 0 0 5 20.1a6.34 6.34 0 0 0 10.86-4.43v-7a8.16 8.16 0 0 0 4.77 1.52v-3.4a4.85 4.85 0 0 1-1-.1z"/></svg></a>
    </div>
    <p style="margin: 8px 0 0 0; padding-top: 6px; border-top: 1px dashed #ccc; font-size: 9.5px; line-height: 1.3; color: #666;">© 2026 XENOW.VN • Di Chuyển Tiết Kiệm.</p>
</footer>

<div id="floatingButtonsContainer" class="floating-container">
    <div class="sub-buttons-group">
        <button type="button" class="float-btn float-intro" onclick="openIntroUrl(); autoCloseMenu();" title="Giới thiệu dịch vụ">📖</button>
        <button type="button" class="float-btn float-posts" onclick="openSeoModalAndList(); autoCloseMenu();" title="Danh sách bài viết">📚</button>
        <a href="https://zalo.me/0917918586" id="floatingZaloLink" target="_blank" class="float-btn float-zalo" onclick="autoCloseMenu()" title="Chat Zalo">💬</a>
        <a href="tel:0917918586" id="floatingCallLink" class="float-btn float-call" onclick="autoCloseMenu()" title="Gọi điện">📞</a>
    </div>
    <button type="button" class="main-trigger-btn ai-star-btn" onclick="toggleFloatingMenu(event)" title="Mở menu nhanh">
        <svg class="ai-star-icon" viewBox="0 0 24 24"><path d="M12 2C12 7.5 16.5 12 22 12C16.5 12 12 16.5 12 22C12 16.5 7.5 12 2 12C7.5 12 12 7.5 12 2Z"/></svg>
    </button>
</div>

<script>
    const WEB_APP_URL = "https://script.google.com/macros/s/AKfycbznrDDbfbSpRBQYu5-y5NpOJ7u6AaPcmJJdRUeSLIVy-BYwf6DkGJK6c6IVlUxmvmgf/exec";
    const POSTS_CACHE_KEY = "xenow_posts_store_v1";
    let autoCloseTimer = null;
    let allPosts = [];
    let rawPostsStore = [];
    let currentPage = 1;
    let currentModalMode = 'intro';
    const postsPerPage = 5;
    let currentSlideIndex = 0;
    let slideInterval = null;
    let cmsQuill = null;

    function ensureCmsQuill() {
        if (!cmsQuill && typeof Quill !== 'undefined' && document.getElementById('cmsQuillEditor')) {
            cmsQuill = new Quill('#cmsQuillEditor', {
                theme: 'snow',
                modules: {
                    toolbar: [
                        [{ header: [1, 2, 3, false] }],
                        ['bold', 'italic', 'underline'],
                        ['link', 'image'],
                        [{ list: 'ordered' }, { list: 'bullet' }],
                        ['clean']
                    ]
                }
            });
        }
    }

    function switchAdminSubTab(tabName) {
        ensureCmsQuill();
        const isPost = tabName === 'post';
        document.getElementById('adminSubTabPost').style.display = isPost ? 'block' : 'none';
        document.getElementById('adminSubTabConfig').style.display = isPost ? 'none' : 'block';
        document.getElementById('adminTabBtnPost').classList.toggle('active', isPost);
        document.getElementById('adminTabBtnConfig').classList.toggle('active', !isPost);
        if (isPost) renderCmsPostsListInAdmin();
    }

    function initSlider() {
        const slides = document.querySelectorAll('.slide-item');
        const dots = document.querySelectorAll('.dot');
        if (slides.length === 0) return;

        function showSlide(index) {
            slides.forEach((slide, i) => {
                slide.classList.remove('active');
                if (dots[i]) dots[i].classList.remove('active');
            });
            slides[index].classList.add('active');
            if (dots[index]) dots[index].classList.add('active');
        }

        function nextSlide() {
            currentSlideIndex = (currentSlideIndex + 1) % slides.length;
            showSlide(currentSlideIndex);
        }

        window.currentSlide = function(index) {
            currentSlideIndex = index;
            showSlide(currentSlideIndex);
            resetInterval();
        }

        function resetInterval() {
            clearInterval(slideInterval);
            slideInterval = setInterval(nextSlide, 3500);
        }
        resetInterval();
    }

    const firebaseConfig = {
      apiKey: "AIzaSyDRaU7w47zX87-N13NFtsCinvz2CNSRD88",
      authDomain: "xenow-db.firebaseapp.com",
      databaseURL: "https://xenow-db-default-rtdb.firebaseio.com",
      projectId: "xenow-db",
      storageBucket: "xenow-db.firebasestorage.app",
      messagingSenderId: "566345783430",
      appId: "1:566345783430:web:01f9eec80c65f784339907"
    };

    let db = null;
    try {
        if (!firebase.apps.length) { firebase.initializeApp(firebaseConfig); }
        db = firebase.database();
    } catch (e) {}

    function slugify(text) {
        if (!text) return "";
        return text.toString().toLowerCase().trim()
            .replace(/^[\d]{4}-[\d]{2}-[\d]{2}-/, '')
            .replace(/à|á|ạ|ả|ã|â|ầ|ấ|ậ|ẩ|ẫ|ă|ằ|ắ|ặ|ẳ|ẵ/g, "a")
            .replace(/è|é|ẹ|ẻ|ẽ|ê|ề|ế|ệ|ể|ễ/g, "e")
            .replace(/ì|í|ị|ỉ|ĩ/g, "i")
            .replace(/ò|ó|ọ|ỏ|õ|ô|ồ|ố|ộ|ổ|ỗ|ơ|ờ|ớ|ợ|ở|ỡ/g, "o")
            .replace(/ù|ú|ụ|ủ|ũ|ư|ừ|ứ|ự|ử|ữ/g, "u")
            .replace(/ỳ|ý|ỵ|ỷ|ỹ/g, "y")
            .replace(/đ/g, "d")
            .replace(/\s+/g, '-')
            .replace(/[^\w\-]+/g, '')
            .replace(/\-\-+/g, '-')
            .replace(/^-+/, '').replace(/-+$/, '');
    }

    function cleanUrlTypo(url) {
        if (!url) return "";
        let clean = url.trim();
        const m = clean.match(/https?:\/\/[^\s"'<>]+/);
        if (m) clean = m[0];
        return clean.replace(/\.jpgg(\?.*)?$/i, '.jpg$1').replace(/\.pngg(\?.*)?$/i, '.png$1');
    }

    function applyRawPostsList(items) {
        rawPostsStore = Array.isArray(items) ? items : [];
        allPosts = rawPostsStore
            .filter(item => item && item.status !== 'hidden' && item.status !== 'draft')
            .map(item => {
                const rawSlug = item.rawSlug || item.slug || item.id || "";
                const cleanSlug = shortenSlug(item.slug || rawSlug || item.title || "");
                const rawBody = item.content || item.body || "";
                const parsedBody = (typeof marked !== 'undefined' && !/<[a-z][\s\S]*>/i.test(rawBody))
                    ? marked.parse(rawBody)
                    : rawBody;
                return {
                    id: item.id || cleanSlug,
                    slug: cleanSlug,
                    rawSlug: rawSlug,
                    title: item.title || cleanSlug || "Bài viết",
                    date: item.date || "",
                    image: cleanUrlTypo(item.image || ""),
                    video: (item.video || "").trim(),
                    description: item.description || "",
                    status: item.status || "published",
                    isFeatured: Boolean(item.featured || item.isFeatured || item.pin),
                    body: parsedBody
                };
            });

        allPosts.sort((a, b) => {
            if (a.isFeatured && !b.isFeatured) return -1;
            if (!a.isFeatured && b.isFeatured) return 1;
            return String(b.date || "").localeCompare(String(a.date || ""));
        });

        renderPostsPage(1);
        renderCmsPostsListInAdmin();
        checkUrlAndOpenPost();
    }

    window.onload = function() {
        loadSavedConfig();
        loadDecapArticles();
        initSlider();
        
        let now = new Date();
        document.getElementById('pickupTime').value = String(now.getHours()).padStart(2, '0') + 'h' + String(now.getMinutes()).padStart(2, '0');
        document.getElementById('pickupDate').value = String(now.getDate()).padStart(2, '0') + '/' + String(now.getMonth() + 1).padStart(2, '0') + '/' + now.getFullYear();
        document.getElementById('quickRouteSelect').value = "";
        document.getElementById('distance').value = "";
        document.getElementById('adminBaseFare').value = "0";
        calculatePrice();
        initRealtimeDatabase();

        document.addEventListener('click', function() {
            if (autoCloseTimer) clearTimeout(autoCloseTimer);
            document.getElementById('floatingButtonsContainer').classList.remove('active');
        });
    };

    async function loadDecapArticles() {
        const statusEl = document.getElementById('cmsAdminStatus');
        try {
            const jsonRes = await fetch(`posts.json?v=${Date.now()}`);
            if (jsonRes.ok) {
                const jsonList = await jsonRes.json();
                if (Array.isArray(jsonList) && jsonList.length > 0) {
                    localStorage.setItem(POSTS_CACHE_KEY, JSON.stringify(jsonList));
                    applyRawPostsList(jsonList);
                    if (statusEl) statusEl.innerText = `Đã nạp ${jsonList.length} bài từ posts.json.`;
                    return;
                }
            }
        } catch (e) {}

        const cachedRaw = localStorage.getItem(POSTS_CACHE_KEY);
        if (cachedRaw) {
            try {
                const cachedArr = JSON.parse(cachedRaw);
                if (Array.isArray(cachedArr) && cachedArr.length > 0) {
                    applyRawPostsList(cachedArr);
                    if (statusEl) statusEl.innerText = `Đang dùng ${cachedArr.length} bài trong bộ nhớ trình duyệt.`;
                    return;
                }
            } catch (e) {}
        }

        try {
            const response = await fetch(`https://api.github.com/repos/ththie/xe-gia-re/contents/content`);
            if (!response.ok) {
                renderPostsPage(1);
                if (statusEl) statusEl.innerText = "Sẵn sàng tạo bài mới hoặc bấm 'Kéo Bài & Video Cũ'.";
                return;
            }
            const files = await response.json();
            if (!Array.isArray(files)) { renderPostsPage(1); return; }

            const mdFiles = files.filter(f => f.name && f.name.endsWith('.md'));
            const ghItems = [];
            for (let file of mdFiles) {
                try {
                    const res = await fetch(file.download_url);
                    if (!res.ok) continue;
                    const text = await res.text();
                    const parsed = parseMarkdownPost(text, file.name);
                    if (parsed) {
                        ghItems.push({
                            id: parsed.slug,
                            slug: parsed.slug,
                            rawSlug: parsed.rawSlug,
                            title: parsed.title,
                            date: parsed.date,
                            image: parsed.image,
                            video: parsed.video,
                            description: parsed.description,
                            status: parsed.status,
                            featured: parsed.isFeatured,
                            content: parsed.rawBody
                        });
                    }
                } catch (err) {}
            }

            if (ghItems.length > 0) {
                localStorage.setItem(POSTS_CACHE_KEY, JSON.stringify(ghItems));
                applyRawPostsList(ghItems);
                if (statusEl) statusEl.innerText = `Đã tải ${ghItems.length} bài từ GitHub. Bấm 'Tải posts.json' để lưu file.`;
            } else {
                renderPostsPage(1);
            }
        } catch (e) {
            renderPostsPage(1);
            if (statusEl) statusEl.innerText = "Sẵn sàng tạo bài viết mới.";
        }
    }

    function parseMarkdownPost(text, filename = "") {
        let title = "", date = "", image = "", video = "", description = "", status = "published", isFeatured = false, body = "";
        let rawSlug = filename.replace(/\.md$/, '');
        let cleanSlug = slugify(rawSlug);
        try {
            const parts = text.split("---");
            if (parts.length >= 3) {
                const frontmatter = parts[1];
                body = parts.slice(2).join("---").trim();
                frontmatter.split(/\r?\n/).forEach(line => {
                    let kv = line.split(":");
                    if (kv.length >= 2) {
                        let key = kv[0].trim();
                        let val = kv.slice(1).join(":").trim().replace(/^["'](.*)["']$/, '$1');
                        if (key === 'title') title = val;
                        if (key === 'date') date = val;
                        if (key === 'image') image = val;
                        if (key === 'video') video = val;
                        if (key === 'description') description = val;
                        if (key === 'status' || key === 'draft') status = val;
                        if (key === 'featured' || key === 'pin') isFeatured = (val === 'true' || val === '1');
                    }
                });
            } else { body = text.trim(); }
            if (!video) {
                const yt = text.match(/(?:https?:\/\/)?(?:www\.)?(?:youtube\.com\/(?:watch\?v=|shorts\/|embed\/)|youtu\.be\/)[a-zA-Z0-9_-]{11}[^\s"'<)]*/);
                if (yt) video = yt[0];
            }
            if (!title) title = rawSlug;
            let parsedBody = typeof marked !== 'undefined' ? marked.parse(body) : body;
            return { slug: cleanSlug, rawSlug, title, date, image, video, description, status, isFeatured, rawBody: body, body: parsedBody };
        } catch (err) { return null; }
    }

    function cmsAutoSlugFromTitle() {
        if (document.getElementById('cmsEditId').value) return;
        document.getElementById('cmsPostSlug').value = slugify(document.getElementById('cmsPostTitle').value);
    }

    function cmsCleanImageField(el) {
        el.value = cleanUrlTypo(el.value);
    }

    function cmsCompressImageFile(file, maxW, quality, done) {
        const reader = new FileReader();
        reader.onload = function(e) {
            const img = new Image();
            img.onload = function() {
                const scale = img.width > maxW ? maxW / img.width : 1;
                const canvas = document.createElement('canvas');
                canvas.width = Math.round(img.width * scale);
                canvas.height = Math.round(img.height * scale);
                canvas.getContext('2d').drawImage(img, 0, 0, canvas.width, canvas.height);
                done(canvas.toDataURL('image/jpeg', quality));
            };
            img.src = e.target.result;
        };
        reader.readAsDataURL(file);
    }

    function cmsCompressThumbFile(input) {
        if (!input.files || !input.files[0]) return;
        cmsCompressImageFile(input.files[0], 900, 0.75, (dataUrl) => {
            document.getElementById('cmsPostImage').value = dataUrl;
            document.getElementById('cmsAdminStatus').innerText = "Đã chọn ảnh đại diện cho bài viết.";
        });
    }

    function cmsInsertImageUrl() {
        ensureCmsQuill();
        const raw = prompt("Dán link ảnh vào đây:");
        if (!raw || !cmsQuill) return;
        const url = cleanUrlTypo(raw);
        const range = cmsQuill.getSelection(true);
        const idx = range ? range.index : cmsQuill.getLength();
        cmsQuill.insertEmbed(idx, 'image', url);
        cmsQuill.setSelection(idx + 1);
    }

    function cmsInsertCompressedBodyImage(input) {
        ensureCmsQuill();
        if (!input.files || !input.files[0] || !cmsQuill) return;
        cmsCompressImageFile(input.files[0], 850, 0.72, (dataUrl) => {
            const range = cmsQuill.getSelection(true);
            const idx = range ? range.index : cmsQuill.getLength();
            cmsQuill.insertEmbed(idx, 'image', dataUrl);
            cmsQuill.setSelection(idx + 1);
        });
    }

    function savePostInAdmin() {
        ensureCmsQuill();
        const title = document.getElementById('cmsPostTitle').value.trim();
        const slug = slugify(document.getElementById('cmsPostSlug').value.trim() || title);
        const statusEl = document.getElementById('cmsAdminStatus');

        if (!title || !slug) {
            alert("Vui lòng nhập tiêu đề bài viết!");
            return;
        }

        const editId = document.getElementById('cmsEditId').value;
        const editDate = document.getElementById('cmsEditDate').value;
        const today = new Date().toISOString().split('T')[0];
        const imgEl = document.getElementById('cmsPostImage');
        cmsCleanImageField(imgEl);

        const item = {
            id: editId || (slug + '-' + Date.now()),
            slug: slug,
            title: title,
            date: editDate || today,
            image: imgEl.value.trim(),
            video: document.getElementById('cmsPostVideo').value.trim(),
            description: document.getElementById('cmsPostDesc').value.trim(),
            featured: document.getElementById('cmsPostFeatured').checked,
            status: 'published',
            content: cmsQuill ? cmsQuill.root.innerHTML : ""
        };

        const nextList = [...rawPostsStore];
        const idx = nextList.findIndex(p => (p.id || p.slug) === editId);
        if (idx > -1) nextList[idx] = item;
        else nextList.unshift(item);

        localStorage.setItem(POSTS_CACHE_KEY, JSON.stringify(nextList));
        applyRawPostsList(nextList);
        resetPostFormInAdmin();
        if (statusEl) statusEl.innerText = "Đã lưu bài! Nhớ bấm 'Tải posts.json' rồi đưa lên GitHub.";
    }

    function editPostInAdmin(id) {
        ensureCmsQuill();
        const p = rawPostsStore.find(x => (x.id || x.slug) === id);
        if (!p) return;
        document.getElementById('cmsEditId').value = p.id || p.slug;
        document.getElementById('cmsEditDate').value = p.date || "";
        document.getElementById('cmsPostTitle').value = p.title || "";
        document.getElementById('cmsPostSlug').value = slugify(p.slug || p.id || "");
        document.getElementById('cmsPostImage').value = p.image || "";
        document.getElementById('cmsPostVideo').value = p.video || "";
        document.getElementById('cmsPostDesc').value = p.description || "";
        document.getElementById('cmsPostFeatured').checked = Boolean(p.featured || p.isFeatured);
        if (cmsQuill) cmsQuill.root.innerHTML = p.content || p.body || "";
        switchAdminSubTab('post');
    }

    function deletePostInAdmin(id) {
        if (!confirm("Xóa bài viết này khỏi danh sách?")) return;
        const nextList = rawPostsStore.filter(x => (x.id || x.slug) !== id);
        localStorage.setItem(POSTS_CACHE_KEY, JSON.stringify(nextList));
        applyRawPostsList(nextList);
        const statusEl = document.getElementById('cmsAdminStatus');
        if (statusEl) statusEl.innerText = "Đã xóa bài. Nhớ bấm 'Tải posts.json' để cập nhật GitHub.";
    }

    function resetPostFormInAdmin() {
        ensureCmsQuill();
        document.getElementById('cmsEditId').value = "";
        document.getElementById('cmsEditDate').value = "";
        document.getElementById('cmsPostTitle').value = "";
        document.getElementById('cmsPostSlug').value = "";
        document.getElementById('cmsPostImage').value = "";
        document.getElementById('cmsPostVideo').value = "";
        document.getElementById('cmsPostDesc').value = "";
        document.getElementById('cmsPostFeatured').checked = false;
        if (cmsQuill) cmsQuill.root.innerHTML = "";
    }

    function renderCmsPostsListInAdmin() {
        const listBox = document.getElementById('cmsAdminPostsList');
        const countEl = document.getElementById('cmsPostCount');
        if (countEl) countEl.innerText = rawPostsStore.length;
        if (!listBox) return;

        if (!rawPostsStore.length) {
            listBox.innerHTML = `<div style="font-size:11px; color:#777; padding:4px;">Chưa có bài viết nào.</div>`;
            return;
        }

        listBox.innerHTML = rawPostsStore.map(p => {
            const pid = p.id || p.slug;
            return `
                <div class="cms-post-item">
                    <span class="cms-post-title">${(p.featured || p.isFeatured) ? '📌 ' : ''}${p.title || p.slug}</span>
                    <span class="cms-item-btns">
                        <button type="button" class="cms-mini-btn" style="background:#0066cc;" onclick="editPostInAdmin('${pid}')">Sửa</button>
                        <button type="button" class="cms-mini-btn" style="background:#dc2626;" onclick="deletePostInAdmin('${pid}')">Xóa</button>
                    </span>
                </div>
            `;
        }).join('');
    }

    function renderPostsPage(page) {
        currentPage = page;
        const container = document.getElementById('postsContainer');
        const pagination = document.getElementById('paginationContainer');
        if (!container) return;

        if (!allPosts || allPosts.length === 0) {
            container.innerHTML = `<p style="text-align: center; color: #777; font-size: 12px;">Chưa có bài viết nào.</p>`;
            if (pagination) pagination.innerHTML = "";
            return;
        }

        const start = (page - 1) * postsPerPage;
        const pageItems = allPosts.slice(start, start + postsPerPage);
        let html = "";
        pageItems.forEach((post) => {
            let pinnedBadge = post.isFeatured ? `<span class="pinned-badge">📌</span>` : "";
            html += `
                <div class="post-card" onclick="viewSinglePost('${post.slug}')">
                    ${pinnedBadge}
                    <img src="${post.image || 'https://images.unsplash.com/photo-1549399542-7e3f8b79c341?w=100'}" alt="XENOW.VN">
                    <div class="post-info">
                        <h4>${post.title || 'Bài viết'}</h4>
                        <p>${post.description || 'Xem chi tiết...'}</p>
                    </div>
                </div>
            `;
        });
        container.innerHTML = html;

        if (pagination) {
            let totalPages = Math.ceil(allPosts.length / postsPerPage);
            let pagHtml = "";
            for (let i = 1; i <= totalPages; i++) {
                pagHtml += `<button class="page-num ${i === page ? 'active' : ''}" onclick="renderPostsPage(${i})">${i}</button>`;
            }
            pagination.innerHTML = pagHtml;
        }
    }

    function updateCornerButtonUI(mode) {
        currentModalMode = mode;
        const btn = document.getElementById('topCornerBtn');
        if (!btn) return;
        if (mode === 'post') {
            btn.className = "close-modal-btn book-now-mode";
            btn.innerHTML = "⚡ ĐẶT XE";
        } else {
            btn.className = "close-modal-btn";
            btn.innerHTML = "✕";
        }
    }

    function handleTopCornerClick() {
        if (currentModalMode === 'post') {
            closeSeoModal();
            document.getElementById('bookingForm').scrollIntoView({ behavior: 'smooth', block: 'start' });
        } else { closeSeoModal(); }
    }

    function getYouTubeEmbedUrl(url) {
        if (!url) return "";
        let videoId = "";
        if (url.includes('/shorts/')) videoId = url.split('/shorts/')[1].split('?')[0].split('/')[0];
        else if (url.includes('youtu.be/')) videoId = url.split('youtu.be/')[1].split('?')[0];
        else if (url.includes('watch?v=')) videoId = url.split('watch?v=')[1].split('&')[0];
        else if (url.includes('embed/')) videoId = url.split('embed/')[1].split('?')[0];
        return videoId ? `https://www.youtube.com/embed/${videoId}` : "";
    }

    const SLUG_NOISE_PHRASES = [
        "-nhap-km-hien-gia-tu-dong",
        "-hien-gia-tu-dong",
        "-nhap-km",
        "-giai-phap-tu-xenowvn",
        "-nhu-xe-nha-tai-xenowvn",
        "-sang-trong-tiet-kiem-30",
        "-dua-don-tan-noi"
    ];
    function shortenSlug(text) {
        let s = slugify(text);
        SLUG_NOISE_PHRASES.forEach(p => { s = s.replace(p, "-"); });
        s = s.replace(/\-\-+/g, "-").replace(/^-+|-+$/g, "");
        if (s.length > 75) {
            let cut = s.slice(0, 75);
            if (cut.includes("-")) cut = cut.slice(0, cut.lastIndexOf("-"));
            s = cut.replace(/^-+|-+$/g, "") || s.slice(0, 75).replace(/^-+|-+$/g, "");
        }
        return s;
    }
    function getCleanPostPath(slug) {
        const cleanSlug = shortenSlug(slug);
        return cleanSlug ? `/${cleanSlug}/` : "/";
    }

    function viewSinglePost(slug) {
        const post = allPosts.find(p => p.slug === slug || p.rawSlug === slug || encodeURIComponent(p.rawSlug) === slug);
        if (!post) return;

        const cleanPath = getCleanPostPath(post.slug);
        const fullCleanUrl = "https://xenow.vn" + cleanPath;
        try {
            window.history.pushState({ postSlug: post.slug }, "", cleanPath);
        } catch (e) {}

        document.title = post.title + " - XENOW.VN";
        document.getElementById('ogTitle').setAttribute('content', post.title);
        document.getElementById('ogUrl').setAttribute('content', fullCleanUrl);
        const canonicalEl = document.querySelector('link[rel="canonical"]');
        if (canonicalEl) canonicalEl.setAttribute('href', fullCleanUrl);
        if (post.image) document.getElementById('ogImage').setAttribute('content', post.image);
        if (post.description) {
            document.getElementById('ogDesc').setAttribute('content', post.description);
            document.getElementById('metaDesc').setAttribute('content', post.description);
        }

        document.getElementById('introArticleView').style.display = 'none';
        document.getElementById('postsListView').style.display = 'none';
        document.getElementById('seoInfoModal').style.display = 'flex';
        document.getElementById('singlePostView').style.display = 'block';
        
        document.getElementById('detailTitle').innerText = post.title;
        document.getElementById('detailDate').innerText = post.date ? ("📅 Ngày đăng: " + post.date) : "";
        document.getElementById('detailContent').innerHTML = post.body;

        let videoContainer = document.getElementById('detailVideoContainer');
        let embedUrl = getYouTubeEmbedUrl(post.video);
        if (embedUrl) {
            videoContainer.innerHTML = `<div class="article-video-box"><iframe src="${embedUrl}" allowfullscreen></iframe></div>`;
            videoContainer.style.display = 'block';
        } else { videoContainer.innerHTML = ""; videoContainer.style.display = 'none'; }
        updateCornerButtonUI('post');
    }

    function openIntroUrl() {
        document.title = "Giới Thiệu Dịch Vụ - XENOW.VN";
        document.getElementById('seoInfoModal').style.display = 'flex';
        switchToIntro();
    }

    function openSeoModalAndList() {
        document.title = "Danh Sách Bài Viết - XENOW.VN";
        document.getElementById('seoInfoModal').style.display = 'flex';
        switchToListPosts();
    }

    function checkUrlAndOpenPost() {
        const urlParams = new URLSearchParams(window.location.search);
        let slug = urlParams.get('p');
        const cleanPath = window.location.pathname.replace(/^\/+|\/+$/g, '');
        if (!slug && cleanPath && cleanPath !== 'index.html' && cleanPath !== 'index-3.html') {
            const parts = cleanPath.split('/');
            slug = decodeURIComponent(parts[parts.length - 1]);
        }
        if (slug === 'gioi-thieu') { openIntroUrl(); return; }
        if (slug === 'bai-viet') { openSeoModalAndList(); return; }
        if (slug && allPosts.length > 0) {
            const targetShort = shortenSlug(slug);
            const matchedPost = allPosts.find(p =>
                p.slug === slug ||
                p.rawSlug === slug ||
                slugify(p.slug) === slugify(slug) ||
                shortenSlug(p.slug) === targetShort
            );
            if (matchedPost) viewSinglePost(matchedPost.slug);
        }
    }

    function backToList() {
        try { window.history.pushState({}, "", "/"); } catch (e) {}
        document.title = "Danh Sách Bài Viết - XENOW.VN";
        document.getElementById('ogUrl').setAttribute('content', "https://xenow.vn/");
        const canonicalEl = document.querySelector('link[rel="canonical"]');
        if (canonicalEl) canonicalEl.setAttribute('href', "https://xenow.vn/");
        document.getElementById('singlePostView').style.display = 'none';
        document.getElementById('postsListView').style.display = 'block';
        updateCornerButtonUI('list');
    }

    function switchToListPosts() {
        document.getElementById('introArticleView').style.display = 'none';
        document.getElementById('postsListView').style.display = 'block';
        document.getElementById('singlePostView').style.display = 'none';
        updateCornerButtonUI('list');
    }

    function switchToIntro() {
        document.getElementById('postsListView').style.display = 'none';
        document.getElementById('introArticleView').style.display = 'block';
        document.getElementById('singlePostView').style.display = 'none';
        updateCornerButtonUI('intro');
    }

    function closeSeoModal() {
        try { window.history.pushState({}, "", "/"); } catch (e) {}
        document.title = "XENOW.VN - Di Chuyển Tiết Kiệm";
        document.getElementById('ogUrl').setAttribute('content', "https://xenow.vn/");
        const canonicalEl = document.querySelector('link[rel="canonical"]');
        if (canonicalEl) canonicalEl.setAttribute('href', "https://xenow.vn/");
        document.getElementById('seoInfoModal').style.display = 'none';
    }

    function applyQuickRoute() {
        const val = document.getElementById('quickRouteSelect').value;
        if (val) {
            const parts = val.split('|');
            document.getElementById('distance').value = parts[0];
            if (parts[1]) document.getElementById('pickupLocation').value = parts[1];
            if (parts[2]) document.getElementById('dropoffLocation').value = parts[2];
            calculatePrice();
        }
    }

    function initRealtimeDatabase() {
        if (!db) return;
        const badge = document.getElementById('dbStatusBadge');
        db.ref('.info/connected').on('value', (snap) => {
            if (badge) {
                if (snap.val() === true) {
                    badge.className = "db-status online";
                    badge.innerText = "🟢 Trạng thái: Đã kết nối Realtime Database";
                } else {
                    badge.className = "db-status offline";
                    badge.innerText = "⚡ Trạng thái: Đang dùng cấu hình cục bộ";
                }
            }
        });
        db.ref('xenow_config').on('value', (snapshot) => {
            const data = snapshot.val();
            if (data) updateUIFromData(data);
        });
        db.ref('xenow_reviews').on('value', (snapshot) => {
            renderDynamicReviews(snapshot.val());
        });
    }

    function renderDynamicReviews(reviewsData) {
        let container = document.getElementById('dynamicReviewsContainer');
        if (!reviewsData) { container.innerHTML = ""; return; }
        let html = "";
        let keys = Object.keys(reviewsData).reverse();
        keys.forEach(key => {
            let r = reviewsData[key];
            let stars = "★".repeat(parseInt(r.rating) || 5) + "☆".repeat(5 - (parseInt(r.rating) || 5));
            let routeText = r.route ? ` (Khách đi ${r.route})` : "";
            html += `<div class="testimonial-box"><div class="testimonial-stars">${stars}</div><p class="testimonial-text">"${r.comment}"</p><p class="testimonial-author">– ${r.author}${routeText}</p></div>`;
        });
        container.innerHTML = html;
    }

    function openReviewModal() { document.getElementById('reviewModal').style.display = 'flex'; }
    function closeReviewModal() { document.getElementById('reviewModal').style.display = 'none'; }

    function setRating(stars) {
        document.getElementById('selectedStarCount').value = stars;
        document.querySelectorAll('#starRatingSelect span').forEach((span, idx) => {
            if (idx < stars) span.classList.add('selected');
            else span.classList.remove('selected');
        });
    }

    function submitReview() {
        let author = document.getElementById('reviewAuthor').value.trim();
        let route = document.getElementById('reviewRoute').value.trim();
        let comment = document.getElementById('reviewComment').value.trim();
        let rating = document.getElementById('selectedStarCount').value;

        if (!author || !comment) { alert("Vui lòng điền tên và nội dung đánh giá!"); return; }
        if (db) {
            db.ref('xenow_reviews').push({
                author,
                route,
                comment,
                rating,
                createdAt: new Date().toISOString()
            }).then(() => {
                alert("🎉 Cảm ơn bạn đã gửi đánh giá!");
                document.getElementById('reviewAuthor').value = "";
                document.getElementById('reviewRoute').value = "";
                document.getElementById('reviewComment').value = "";
                closeReviewModal();
            });
        }
    }

    function toggleSnowEffect(status) {
        let existingFlakes = document.querySelectorAll('.snowflake');
        if (status === 'on' && existingFlakes.length === 0) {
            const flakeIcons = ['❄', '❅', '❆', '•'];
            for (let i = 0; i < 15; i++) {
                let flake = document.createElement('div');
                flake.className = 'snowflake';
                flake.innerHTML = flakeIcons[Math.floor(Math.random() * flakeIcons.length)];
                flake.style.left = `${Math.random() * 100}vw`;
                flake.style.animationDelay = `${Math.random() * 10}s, ${Math.random() * 5}s`;
                flake.style.animationDuration = `${7 + Math.random() * 8}s, 3s`;
                flake.style.fontSize = `${10 + Math.random() * 14}px`;
                flake.style.opacity = Math.random() * 0.7 + 0.3;
                document.body.appendChild(flake);
            }
        } else if (status === 'off') {
            existingFlakes.forEach(f => f.remove());
        }
    }

    function updateUIFromData(data) {
        if (data.theme) {
            applyThemeInstant(data.theme);
            document.getElementById('selectedThemeValue').value = data.theme;
            localStorage.setItem('cfg_theme', data.theme);
        }
        let snowStatus = data.snowEffect || 'off';
        document.getElementById('adminSnowEffect').value = snowStatus;
        toggleSnowEffect(snowStatus);

        const activeEl = document.activeElement;
        const defaultDisc = data.discount !== undefined ? data.discount : 30;
        if (data.baseFare !== undefined && activeEl.id !== 'adminBaseFare') document.getElementById('adminBaseFare').value = data.baseFare;
        if (data.rate7 !== undefined && activeEl.id !== 'adminRate7') document.getElementById('adminRate7').value = data.rate7;
        if (data.rate4 !== undefined && activeEl.id !== 'adminRate4') document.getElementById('adminRate4').value = data.rate4;
        if (data.discount !== undefined && activeEl.id !== 'adminDiscount') document.getElementById('adminDiscount').value = data.discount;
        if (activeEl.id !== 'adminDiscount1N2D') {
            document.getElementById('adminDiscount1N2D').value = (data.discount1N2D !== undefined) ? data.discount1N2D : defaultDisc;
        }
        if (activeEl.id !== 'adminDiscount2N3D') {
            document.getElementById('adminDiscount2N3D').value = (data.discount2N3D !== undefined) ? data.discount2N3D : defaultDisc;
        }
        if (data.package1 !== undefined && activeEl.id !== 'adminPackage1') document.getElementById('adminPackage1').value = data.package1;
        if (data.package2 !== undefined && activeEl.id !== 'adminPackage2') document.getElementById('adminPackage2').value = data.package2;
        
        let phone = data.phone || "0917918586";
        if (activeEl.id !== 'adminPhoneInput') document.getElementById('adminPhoneInput').value = phone;
        document.getElementById('mainHotlineText').innerText = phone;
        document.getElementById('floatingCallLink').href = `tel:${phone}`;
        document.getElementById('floatingZaloLink').href = `https://zalo.me/${phone}`;

        let marquee = data.marquee || "🛡️ An toàn &nbsp;|&nbsp; ✨ Xe thơm sạch &nbsp;|&nbsp; 💰 Tiết kiệm 30% &nbsp;|&nbsp; ⏰ Đúng giờ 24/7";
        if (activeEl.id !== 'adminMarqueeText') document.getElementById('adminMarqueeText').value = marquee;
        document.getElementById('marqueeText').innerHTML = marquee;

        for(let i=1; i<=5; i++) {
            if (data['img' + i]) { document.getElementById('adminImg' + i).value = data['img' + i]; document.getElementById('slideImg' + i).src = data['img' + i]; }
            if (data['cap' + i]) { document.getElementById('adminCap' + i).value = data['cap' + i]; document.getElementById('caption' + i).innerText = data['cap' + i]; }
        }
        if (data.admin_password) localStorage.setItem('admin_password', data.admin_password);
        calculatePrice();
    }

    function applyThemeInstant(themeName) {
        document.body.className = themeName;
        let bgCode = "linear-gradient(135deg, #0f4c81 0%, #1b262c 100%)";
        if (themeName === 'eco-green') bgCode = "linear-gradient(135deg, #2e7d32 0%, #a5d6a7 100%)";
        if (themeName === 'modern-gray') bgCode = "linear-gradient(135deg, #e9ecef 0%, #ced4da 100%)";
        let instantStyle = document.getElementById('instant-theme-style');
        if (instantStyle) instantStyle.innerHTML = `body { background: ${bgCode} !important; }`;
    }

    function calculatePrice() {
        let carType = parseInt(document.getElementById('carType').value);
        let tripType = parseInt(document.getElementById('tripType').value);
        let rawDistance = document.getElementById('distance').value.trim();
        let distance = parseFloat(rawDistance);
        let baseFare = parseFloat(document.getElementById('adminBaseFare').value) || 0;
        let rate7 = parseFloat(document.getElementById('adminRate7').value) || 0;
        let rate4 = parseFloat(document.getElementById('adminRate4').value) || 0;
        let discountPercent = parseFloat(document.getElementById('adminDiscount').value) || 0;
        let discount1N2D = parseFloat(document.getElementById('adminDiscount1N2D').value);
        if (isNaN(discount1N2D)) discount1N2D = discountPercent;
        let discount2N3D = parseFloat(document.getElementById('adminDiscount2N3D').value);
        if (isNaN(discount2N3D)) discount2N3D = discountPercent;
        let pkg1Fee = parseFloat(document.getElementById('adminPackage1').value) || 0;
        let pkg2Fee = parseFloat(document.getElementById('adminPackage2').value) || 0;

        let distanceLabel = document.getElementById('distanceLabel');
        if (tripType === 2 || tripType === 3 || tripType === 4) {
            distanceLabel.innerText = "Quãng đường 1 chiều (Km)";
        } else {
            distanceLabel.innerText = "Quãng đường dự kiến (Km)";
        }

        if (rawDistance === "" || isNaN(distance) || distance <= 0) {
            document.getElementById('totalPrice').innerText = (baseFare > 0 ? baseFare.toLocaleString('vi-VN') : "0") + " VNĐ";
            document.getElementById('priceNote').innerHTML = "* Giá cước áp dụng chiều đi/về tiêu chuẩn. Chưa bao gồm phí BOT.";
            return;
        }

        let ratePerKm = (carType === 7) ? rate7 : rate4;
        let calculatedPrice = distance * ratePerKm;
        let basePrice = (calculatedPrice < baseFare) ? baseFare : calculatedPrice;

        let finalPrice = basePrice;
        let noteHTML = "* Giá cước áp dụng chiều đi/về tiêu chuẩn. Chưa bao gồm phí BOT.";

        if (tripType === 2) {
            let returnDiscount = basePrice * (discountPercent / 100);
            finalPrice = Math.round(basePrice + (basePrice - returnDiscount));
            noteHTML = `* Đã tính 2 chiều, giảm ${discountPercent}% chiều về.`;
        } else if (tripType === 3) {
            let returnDiscount1N2D = basePrice * (discount1N2D / 100);
            finalPrice = Math.round(basePrice + (basePrice - returnDiscount1N2D) + pkg1Fee);
            noteHTML = `* Đã tính 2 chiều (giảm ${discount1N2D}% chiều về) + gói 1 đêm 2 ngày (+${pkg1Fee.toLocaleString('vi-VN')} VNĐ).`;
        } else if (tripType === 4) {
            let returnDiscount2N3D = basePrice * (discount2N3D / 100);
            finalPrice = Math.round(basePrice + (basePrice - returnDiscount2N3D) + pkg2Fee);
            noteHTML = `* Đã tính 2 chiều (giảm ${discount2N3D}% chiều về) + gói 2 đêm 3 ngày (+${pkg2Fee.toLocaleString('vi-VN')} VNĐ).`;
        }

        document.getElementById('totalPrice').innerText = finalPrice.toLocaleString('vi-VN') + " VNĐ";
        document.getElementById('priceNote').innerHTML = noteHTML;
    }

    function toggleAdmin() {
        let pass = prompt("Nhập mật khẩu quản trị:");
        if (pass === null) return;
        let validPass = localStorage.getItem('admin_password') || "123456";
        if (pass === validPass) {
            let panel = document.getElementById('adminPanel');
            let willOpen = (panel.style.display !== 'block');
            panel.style.display = willOpen ? 'block' : 'none';
            if (willOpen) switchAdminSubTab('post');
        } else {
            alert("Mật khẩu sai!");
        }
    }

    function saveAdminConfig() {
        let currentTheme = document.getElementById('selectedThemeValue').value;
        let snowStatus = document.getElementById('adminSnowEffect').value;
        let discVal = parseFloat(document.getElementById('adminDiscount').value) || 0;
        let disc1N2DVal = parseFloat(document.getElementById('adminDiscount1N2D').value);
        if (isNaN(disc1N2DVal)) disc1N2DVal = discVal;
        let disc2N3DVal = parseFloat(document.getElementById('adminDiscount2N3D').value);
        if (isNaN(disc2N3DVal)) disc2N3DVal = discVal;

        let configData = {
            theme: currentTheme,
            snowEffect: snowStatus,
            baseFare: parseFloat(document.getElementById('adminBaseFare').value) || 0,
            rate7: parseFloat(document.getElementById('adminRate7').value) || 0,
            rate4: parseFloat(document.getElementById('adminRate4').value) || 0,
            discount: discVal,
            discount1N2D: disc1N2DVal,
            discount2N3D: disc2N3DVal,
            package1: parseFloat(document.getElementById('adminPackage1').value) || 0,
            package2: parseFloat(document.getElementById('adminPackage2').value) || 0,
            phone: document.getElementById('adminPhoneInput').value.trim(),
            marquee: document.getElementById('adminMarqueeText').value.trim(),
            updatedAt: new Date().toISOString()
        };

        for(let i=1; i<=5; i++) {
            configData['img' + i] = document.getElementById('adminImg' + i).value.trim();
            configData['cap' + i] = document.getElementById('adminCap' + i).value.trim();
        }
        let newPass = document.getElementById('adminNewPassword').value.trim();
        configData.admin_password = newPass ? newPass : (localStorage.getItem('admin_password') || "123456");

        applyThemeInstant(currentTheme);
        localStorage.setItem('cfg_theme', currentTheme);
        toggleSnowEffect(snowStatus);
        localStorage.setItem('cfg_snow', snowStatus);
        calculatePrice();

        if (db) {
            db.ref('xenow_config').set(configData).then(() => { alert("☁️ ĐÃ LƯU & ĐỒNG BỘ THÀNH CÔNG!"); });
        }
        document.getElementById('adminNewPassword').value = "";
        document.getElementById('adminPanel').style.display = 'none';
    }

    function loadSavedConfig() {
        let theme = localStorage.getItem('cfg_theme') || 'tech-blue';
        applyThemeInstant(theme);
        document.getElementById('selectedThemeValue').value = theme;
        let snowStatus = localStorage.getItem('cfg_snow') || 'off';
        document.getElementById('adminSnowEffect').value = snowStatus;
        toggleSnowEffect(snowStatus);
    }

    function selectTheme(t) {
        document.getElementById('selectedThemeValue').value = t;
        applyThemeInstant(t);
        localStorage.setItem('cfg_theme', t);
    }

    function toggleFloatingMenu(event) {
        event.stopPropagation();
        let container = document.getElementById('floatingButtonsContainer');
        container.classList.toggle('active');
        if (autoCloseTimer) clearTimeout(autoCloseTimer);
        if (container.classList.contains('active')) {
            autoCloseTimer = setTimeout(() => { container.classList.remove('active'); }, 5000);
        }
    }

    function autoCloseMenu() {
        if (autoCloseTimer) clearTimeout(autoCloseTimer);
        document.getElementById('floatingButtonsContainer').classList.remove('active');
    }

    function submitBooking() {
        let name = document.getElementById('customerName').value.trim();
        let phone = document.getElementById('customerPhone').value.trim();
        let pickup = document.getElementById('pickupLocation').value.trim();
        let dropoff = document.getElementById('dropoffLocation').value.trim();
        let time = document.getElementById('pickupTime').value.trim();
        let date = document.getElementById('pickupDate').value.trim();
        let distance = document.getElementById('distance').value.trim();
        let currentPhone = (document.getElementById('adminPhoneInput').value.trim() || "0917918586").replace(/\s+/g, '');

        const hasRouteOrKm = Boolean(pickup || dropoff || (distance && parseFloat(distance) > 0));
        if (!name && !phone && !hasRouteOrKm) {
            alert("Quý khách vui lòng nhập Tên, Số điện thoại và chọn tuyến đường hoặc nhập Điểm đón, Điểm đến, số Km trước khi gửi yêu cầu đặt xe.");
            document.getElementById('customerName').focus();
            return;
        }
        if (!name) {
            alert("Vui lòng nhập Tên quý khách hàng!");
            document.getElementById('customerName').focus();
            return;
        }
        if (!phone) {
            alert("Vui lòng nhập Số điện thoại liên hệ!");
            document.getElementById('customerPhone').focus();
            return;
        }
        if (!pickup || !dropoff || !distance || parseFloat(distance) <= 0) {
            alert("Vui lòng chọn tuyến đường nhanh hoặc điền đủ Điểm đón, Điểm đến và Km!");
            if (!pickup) document.getElementById('pickupLocation').focus();
            else if (!dropoff) document.getElementById('dropoffLocation').focus();
            else document.getElementById('distance').focus();
            return;
        }

        let carTypeText = document.getElementById('carType').value === '7' ? "Xe 7 Chỗ" : "Xe 4 Chỗ";
        let tripTypeSelect = document.getElementById('tripType');
        let tripTypeText = tripTypeSelect.options[tripTypeSelect.selectedIndex].text;
        let priceText = document.getElementById('totalPrice').innerText;

        let message = `🚗 YÊU CẦU ĐẶT XE XENOW.VN\n\n` +
                    `• Loại xe: ${carTypeText}\n` +
                    `• Hình thức: ${tripTypeText}\n` +
                    `• Khách hàng: ${name}\n` +
                    `• SĐT: ${phone}\n` +
                    `• Đón: ${pickup}\n` +
                    `• Đến: ${dropoff}\n` +
                    `• Thời gian: ${time} - Ngày ${date}\n` +
                    `• Quãng đường: ${distance} Km\n` +
                    `• Dự kiến: ${priceText}\n\n` +
                    `Nhờ nhà xe xác nhận giúp nhé!`;

        if (WEB_APP_URL) {
            let params = new URLSearchParams({ carType: carTypeText, tripType: tripTypeText, customerName: name, customerPhone: phone, pickupLocation: pickup, dropoffLocation: dropoff, pickupTime: time, pickupDate: date, distance: distance, totalPrice: priceText });
            let sendBeacon = new Image();
            sendBeacon.src = WEB_APP_URL + "?" + params.toString();
        }

        if (navigator.clipboard && navigator.clipboard.writeText) {
            navigator.clipboard.writeText(message).catch(() => {});
        }

        let zaloDirectUrl = `https://zalo.me/${currentPhone}?text=${encodeURIComponent(message)}`;
        document.getElementById('successZaloLink').href = zaloDirectUrl;
        document.getElementById('successCallLink').href = `tel:${currentPhone}`;
        document.getElementById('bookingForm').style.display = 'none';
        document.getElementById('successBox').style.display = 'block';

        window.location.href = zaloDirectUrl;
    }

    function resetBookingForm() {
        document.getElementById('successBox').style.display = 'none';
        document.getElementById('bookingForm').style.display = 'block';
    }
</script>
</body>
</html>
