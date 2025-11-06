Q5_LIFE_SHIFT = {
    "id": "life_shift_timing",
    "type": "single_choice",
    "question": (
        "처음으로 ‘세상의 공기’가 바뀐 것 같은 순간이 있었나요? \n"
        "꼭 어린 시절일 필요는 없습니다. \n"
        "어떤 사람에게는 초등학교 즈음,  \n"
        "어떤 사람에게는 사춘기나 성인 초반에 찾아옵니다. \n"
        "그 변화의 시기와 가장 가까운 느낌을 골라주세요."
        ),
    "options": [
        {"id": "child",       "text": "아직 세상에 대해 잘 모르던 때, 공기가 갑자기 달라졌다. (~초등 저학년)", "condition": "pre_puberty"},
        {"id": "puberty_start",     "text": "친구 관계와 세상의 규칙이 복잡해지기 시작했던 시기였다. (초등 고학년~사춘기 초반)", "condition": "puberty_start"},
        {"id": "puberty",           "text": "내 안에서 충돌이 생기고, 스스로와 싸우기 시작했던 시기였다. (사춘기)", "condition": "puberty"},
        {"id": "post_puberty",      "text": "막 성인이 될 즈음, 스스로 선택해야 한다는 책임이 찾아오던 시기였다. (10대 후반~성년 초반)", "condition": "post_puberty"},
        {"id": "20s",         "text": "사회에 뛰어들며, 세상이 진짜로 무게를 실어오기 시작했던 시기였다. (20대 초중반)", "condition": "early_20s_only"},
        {"id": "no_shift",          "text": "아직 그런 순간이 없거나, 잘 떠오르지 않는다.", "condition": "no_shift_option"},
        {"id": "turmoil", "text": "내 인생은 매 순간이 파란만장했어서, 특별히 더 많이 변한 적이 있는지는 잘 모르겠다.", "condition": "always"}
    ]
}
