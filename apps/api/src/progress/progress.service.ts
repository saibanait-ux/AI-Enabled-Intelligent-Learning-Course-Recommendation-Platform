import { Injectable, NotFoundException, BadRequestException } from "@nestjs/common";
import { PrismaService } from "../prisma/prisma.service";

@Injectable()
export class ProgressService {
  constructor(private prisma: PrismaService) {}

  async update(userId: string, data: any) {
    if (data.secondsWatched < 0) {
      throw new BadRequestException("Invalid watch time");
    }

    const enrollment = await this.prisma.enrollment.findFirst({
      where: { userId, courseId: data.courseId, status: "ACTIVE" }
    });

    if (!enrollment) {
      throw new NotFoundException("Active enrollment not found");
    }

    const lesson = await this.prisma.lesson.findFirst({
      where: { id: data.lessonId, courseId: data.courseId }
    });

    if (!lesson) {
      throw new NotFoundException("Lesson not found");
    }

    return this.prisma.progress.upsert({
      where: {
        enrollmentId_lessonId: {
          enrollmentId: enrollment.id,
          lessonId: lesson.id
        }
      },
      update: {
        secondsWatched: data.secondsWatched,
        completed: Boolean(data.completed),
        completedAt: data.completed ? new Date() : null
      },
      create: {
        enrollmentId: enrollment.id,
        lessonId: lesson.id,
        secondsWatched: data.secondsWatched,
        completed: Boolean(data.completed),
        completedAt: data.completed ? new Date() : null
      }
    });
  }

  async getCourseProgress(userId: string, courseId: string) {
    const enrollment = await this.prisma.enrollment.findFirst({
      where: { userId, courseId }
    });

    if (!enrollment) {
      throw new NotFoundException("Enrollment not found");
    }

    const totalLessons = await this.prisma.lesson.count({
      where: { courseId }
    });

    const completedLessons = await this.prisma.progress.count({
      where: { enrollmentId: enrollment.id, completed: true }
    });

    return {
      totalLessons,
      completedLessons,
      percentage: totalLessons
        ? Math.round((completedLessons / totalLessons) * 100)
        : 0
    };
  }
}
