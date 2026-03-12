# Copyright (c) 2022-2026, The Isaac Lab Project Developers (https://github.com/isaac-sim/IsaacLab/blob/main/CONTRIBUTORS.md).
# All rights reserved.
#
# SPDX-License-Identifier: BSD-3-Clause

from isaaclab.utils import configclass

from .rough_env_cfg import PM01RoughEnvCfg


@configclass
class PM01FlatEnvCfg(PM01RoughEnvCfg):
    def __post_init__(self):
        # post init of parent
        super().__post_init__()

        # change terrain to flat
        self.scene.terrain.terrain_type = "plane"
        self.scene.terrain.terrain_generator = None
        # no height scan
        self.scene.height_scanner = None
        self.observations.policy.height_scan = None
        # no terrain curriculum
        self.curriculum.terrain_levels = None
        # self.rewards.feet_air_time.weight = 1.0
        self.rewards.feet_air_time.params["threshold"] = 0.5
    
        self.rewards.feet_air_time.params["threshold"] = 0.3  # 0.6
        self.rewards.feet_air_time.weight = 0.3
        self.rewards.track_lin_vel_xy_exp.weight = 1.75
        self.rewards.track_ang_vel_z_exp.weight = 0.5

        self.rewards.undesired_contacts = None
        self.rewards.flat_orientation_l2.weight = -1.0
        self.rewards.dof_torques_l2.weight = -1e-5  # -2.5e-5 
        self.rewards.action_rate_l2.weight = -0.1   
        self.rewards.dof_acc_l2.weight = -2.5e-6    #-2.5e-6
        self.rewards.feet_slide.weight = -0.5

        self.rewards.joint_deviation_arms.weight = -0.5 #0.1
        self.rewards.joint_deviation_hip.weight = -0.1
        self.rewards.joint_deviation_torso.weight = -0.3 #0.1
        self.rewards.joint_deviation_knee.weight = -0.1

        self.rewards.stand_still.weight = -1.0       

        self.commands.base_velocity.ranges.lin_vel_x = (0.0, 1.0)
        self.commands.base_velocity.ranges.lin_vel_y = (0.0, 0.0)
        self.commands.base_velocity.ranges.ang_vel_z = (-1.0, 1.0)      

        self.commands.base_velocity.ranges.lin_vel_x = (0.0, 1.0)
        self.commands.base_velocity.ranges.lin_vel_y = (0.0, 0.0)
        self.commands.base_velocity.ranges.ang_vel_z = (-1.0, 1.0)


class PM01FlatEnvCfg_PLAY(PM01FlatEnvCfg):
    def __post_init__(self) -> None:
        # post init of parent
        super().__post_init__()

        # make a smaller scene for play
        self.scene.num_envs = 50
        self.scene.env_spacing = 2.5
        # disable randomization for play
        self.observations.policy.enable_corruption = False
        # remove random pushing
        self.events.base_external_force_torque = None
        self.events.push_robot = None
