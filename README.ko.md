# Tropical Luxury Villa

[English / All languages](README.md)

ap2332와 OpenAI Codex가 공동으로 만든 Blender 절차적 건축 프로젝트입니다. AI로 생성한 코드, 모델, 렌더링을 포함합니다.

![수영장과 빌라](renders/Swimming_Pool.png)

[Blender 프로젝트 다운로드](https://github.com/ap2332/blender1/releases/download/v1.0.0/Tropical_Luxury_Villa.blend) · [15초 카메라 영상 재생 또는 다운로드](https://github.com/ap2332/blender1/releases/download/v1.0.0/Tropical_Luxury_Villa_Golden_Hour.mp4) · [렌더 이미지 6장](renders/)

## 장면 보기

Blender 5.3.1에서 프로젝트를 여세요. 장면에는 2층 빌라, 침실 3개, 개방형 거실과 식당, 인피니티 풀, 열대 정원이 있습니다. 절차적 재질을 사용하므로 외부 자료를 다운로드할 필요가 없습니다.

- 1–360프레임은 골든아워를 배경으로 빌라를 도는 초당 24프레임의 카메라 영상입니다. 숫자 키패드의 0으로 카메라 뷰를 켜고 스페이스바로 재생하세요.
- 400프레임으로 이동하면 야간 조명을 미리 볼 수 있습니다. 이 프레임은 영상 범위 밖에 있습니다.
- ‘09 | Photography’ 컬렉션에서 다른 카메라를 선택하고 Ctrl + 숫자 키패드 0으로 구도를 전환하세요.

## 다시 빌드하기

스크립트를 별도의 빈 폴더에 넣고 해당 폴더에서 다음 명령을 실행하세요. 같은 이름의 파일을 덮어쓰므로 수정한 버전은 먼저 백업하세요.

```sh
blender -b --factory-startup -P Blender_Build_Script.py -- build
```

끝의 `-- build`을 빼면 1920 × 1080 PNG 6장도 내보냅니다. 스크립트는 카메라 키프레임을 생성하며, 영상은 Cycles로 프레임별로 렌더링한 뒤 H.264로 인코딩합니다. 릴리스 영상은 12개 샘플과 OptiX 노이즈 제거를 사용하며, 프로젝트 기본값은 96개 샘플입니다.

## 라이선스

[MIT-0](LICENSE-mit-0.md) OR [0BSD](LICENSE-0bsd.md) OR [CC0-1.0](LICENSE-cc0.md)
