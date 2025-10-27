# 게임 내 객체들의 생성과 소멸을 관리하는 모듈

# layer 0: Background Objects
# layer 1: Foreground Objects

world = [[], [], []]  # 게임 내 객체들을 담는 리스트

def add_object(o, depth=0):
    world[depth].append(o)

def add_objects(ol, depth=0):
    world[depth] += ol

def remove_object(o):
    for layer in world:
        if o in layer:
            layer.remove(o)
            return
    raise Exception("world에 없는 객체를 지우려고 합니다.")

def update():
    # 업데이트 도중 추가/삭제로 인한 문제 방지: 레이어 복사본으로 순회
    for layer in world:
        for o in list(layer):
            o.update()

def render():
    # 렌더 도중 추가/삭제로 인한 문제 방지: 레이어 복사본으로 순회
    for layer in world:
        for o in list(layer):
            o.draw()
