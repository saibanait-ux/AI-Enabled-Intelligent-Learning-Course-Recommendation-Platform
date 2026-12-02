
import { Body, Controller, Get, Param, Post, UseGuards } from "@nestjs/common";
import { ProgressService } from "./progress.service";
import { JwtAuthGuard } from "../auth/guards/jwt-auth.guard";
import { CurrentUser } from "../auth/decorators/current-user.decorator";

@Controller("progress")
@UseGuards(JwtAuthGuard)
export class ProgressController {
  constructor(private progressService: ProgressService) {}

  @Post("watch")
  update(@CurrentUser() user: any, @Body() body: any) {
    return this.progressService.update(user.userId, body);
  }

  @Get(":courseId")
  getProgress(
    @CurrentUser() user: any,
    @Param("courseId") courseId: string
  ) {
    return this.progressService.getCourseProgress(user.userId, courseId);
  }
}
