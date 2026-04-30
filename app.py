# 번역을 위한 deep-translator 라이브러리를 추가로 설치합니다.
!pip install gradio textblob deep-translator

import gradio as gr
from textblob import TextBlob
from deep_translator import GoogleTranslator

def analyze_sentiment_korean(text):
    """
    한국어 입력을 영어로 번역한 뒤 감정을 분석하는 함수
    """
    if not text.strip():
        return "분석할 텍스트를 입력해주세요.", ""

    try:
        # 1. 입력된 텍스트를 영어로 자동 번역
        translator = GoogleTranslator(source='auto', target='en')
        translated_text = translator.translate(text)

        # 2. 번역된 영어 텍스트로 감정 분석 (TextBlob)
        blob = TextBlob(translated_text)
        polarity = blob.sentiment.polarity

        # 3. 점수에 따른 감정 분류
        if polarity > 0.1:
            sentiment_label = "😊 긍정적 (Positive)"
        elif polarity < -0.1:
            sentiment_label = "😞 부정적 (Negative)"
        else:
            sentiment_label = "😐 중립적 (Neutral)"

        # 결과 문자열 포맷팅
        result_text = (
            f"분석 결과: {sentiment_label}\n"
            f"감성 점수: {polarity:.2f} (범위: -1.0 ~ 1.0)"
        )

        return result_text, translated_text

    except Exception as e:
        return f"오류가 발생했습니다: {e}", ""

# Gradio 웹 인터페이스
with gr.Blocks(theme=gr.themes.Soft()) as demo:
    gr.Markdown("# 📊 문장 감정 분석기 (한국어 지원 🇰🇷)")
    gr.Markdown(
        "사용자가 입력한 문장이 **긍정적인지, 부정적인지** 분석합니다.\n"
        "한국어를 입력하면 영어로 자동 번역한 뒤 정확하게 분석해 줍니다!"
    )

    with gr.Row():
        with gr.Column():
            # 입력 창
            input_text = gr.Textbox(
                label="텍스트 입력",
                placeholder="한국어 또는 영어로 문장을 입력하세요 (예: 오늘 날씨가 정말 좋아서 기분이 최고야!)",
                lines=5
            )
            # 실행 버튼
            analyze_btn = gr.Button("감정 분석하기", variant="primary")

        with gr.Column():
            # 최종 분석 결과 창
            output_text = gr.Textbox(
                label="분석 결과",
                interactive=False,
                lines=3
            )
            # 참고용 번역 결과 창 (어떻게 번역되어 분석되었는지 확인)
            translated_output = gr.Textbox(
                label="참고: 영어 번역 결과",
                interactive=False,
                lines=2
            )

    # 버튼 클릭 이벤트 연결 (출력값이 2개로 늘어남)
    analyze_btn.click(
        fn=analyze_sentiment_korean,
        inputs=input_text,
        outputs=[output_text, translated_output]
    )

# 웹 서버 구동
demo.launch(