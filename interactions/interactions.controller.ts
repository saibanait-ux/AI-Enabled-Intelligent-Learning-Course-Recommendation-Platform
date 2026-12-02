import {
  Controller, Post, Body, UseGuards, BadRequestException
} from "@nestjs/common";
import { IsEnum, IsString, IsOptional } from "class-validator";
import { InteractionEvent } from "@prisma/client";
import { PrismaService } from "../prisma/prisma.service";
import { JwtAuthGuard } from "../auth/guards/jwt-auth.guard";
import { CurrentUser } from "../auth/decorators/current-user.decorator";

class CreateInteractionDto {
  @IsString()
  courseId: string;

  @IsEnum(InteractionEvent)
  event: InteractionEvent;

  @IsOptional()
  meta?: any;
}

const allowedEvents = [
  InteractionEvent.VIEW,
  InteractionEvent.WISHLIST,
  InteractionEvent.START_LESSON,
  InteractionEvent.FINISH_LESSON,
  InteractionEvent.RATE,
  InteractionEvent.SEARCH
];

@UseGuards(JwtAuthGuard)
@Controller("interactions")
export class InteractionsController {
  constructor(private prisma: PrismaService) {}

  @Post()
  async create(@Body() dto: CreateInteractionDto, @CurrentUser() user: any) {
    if (!allowedEvents.includes(dto.event)) {
      throw new BadRequestException("Unsupported interaction event");
    }

    const course = await this.prisma.course.findFirst({
      where: { id: dto.courseId, published: true }
    });

    if (!course) throw new BadRequestException("Course not found");

    return this.prisma.interaction.create({
      data: {
        userId: user.userId,
        courseId: dto.courseId,
        event: dto.event,
        meta: dto.meta
      }
    });
  }
}
