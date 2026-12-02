import { Controller, Post, Get, Body, UseGuards } from "@nestjs/common";
import { IsString } from "class-validator";
import { EnrollmentsService } from "./enrollments.service";
import { JwtAuthGuard } from "../auth/guards/jwt-auth.guard";
import { CurrentUser } from "../auth/decorators/current-user.decorator";

class EnrollDto {
  @IsString()
  courseId: string;
}

@UseGuards(JwtAuthGuard)
@Controller("enrollments")
export class EnrollmentsController {
  constructor(private service: EnrollmentsService) {}

  @Post()
  enroll(@Body() dto: EnrollDto, @CurrentUser() user: any) {
    return this.service.enroll(user.userId, dto.courseId);
  }

  @Get("me")
  myEnrollments(@CurrentUser() user: any) {
    return this.service.myEnrollments(user.userId);
  }
}
