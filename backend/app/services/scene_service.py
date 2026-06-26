from sqlalchemy.orm import Session

from app.models.scene import Scene, SceneRule


class SceneService:
    def __init__(self, db: Session):
        self.db = db

    def list_scenes(self, user_id: int):
        return (
            self.db.query(Scene)
            .filter(Scene.user_id == user_id)
            .order_by(Scene.created_at.desc())
            .all()
        )

    def create_scene(self, user_id: int, data) -> Scene:
        scene = Scene(
            name=data.name,
            icon=data.icon,
            user_id=user_id,
            is_auto=data.is_auto,
        )
        self.db.add(scene)
        self.db.commit()
        self.db.refresh(scene)
        return scene

    def get_scene(self, scene_id: int, user_id: int) -> Scene | None:
        return self.db.query(Scene).filter(Scene.id == scene_id, Scene.user_id == user_id).first()

    def update_scene(self, scene_id: int, user_id: int, data) -> Scene | None:
        scene = self.get_scene(scene_id, user_id)
        if not scene:
            return None
        update_data = data.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(scene, key, value)
        self.db.commit()
        self.db.refresh(scene)
        return scene

    def delete_scene(self, scene_id: int, user_id: int) -> bool:
        scene = self.get_scene(scene_id, user_id)
        if not scene:
            return False
        self.db.delete(scene)
        self.db.commit()
        return True

    def add_rule(self, scene_id: int, user_id: int, data) -> SceneRule | None:
        scene = self.get_scene(scene_id, user_id)
        if not scene:
            return None
        rule = SceneRule(
            scene_id=scene_id,
            trigger_type=data.trigger_type,
            trigger_condition=data.trigger_condition or {},
            actions=data.actions or {},
        )
        self.db.add(rule)
        self.db.commit()
        self.db.refresh(rule)
        return rule

    def delete_rule(self, scene_id: int, rule_id: int, user_id: int) -> bool:
        scene = self.get_scene(scene_id, user_id)
        if not scene:
            return False
        rule = self.db.query(SceneRule).filter(SceneRule.id == rule_id, SceneRule.scene_id == scene_id).first()
        if not rule:
            return False
        self.db.delete(rule)
        self.db.commit()
        return True

    def trigger_scene(self, scene_id: int, user_id: int):
        scene = self.get_scene(scene_id, user_id)
        if not scene:
            return None
        # Execute all rules' actions
        results = []
        for rule in scene.rules:
            if rule.actions:
                results.append({"rule_id": rule.id, "actions": rule.actions})
        return {"scene_id": scene.id, "executed": results}
