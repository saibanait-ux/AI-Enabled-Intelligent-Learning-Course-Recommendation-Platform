import { Injectable, NotFoundException, ConflictException } from "@nestjs/common";
import { PrismaService } from "../prisma/prisma.service";

@Injectable()
export class EnrollmentsService {
  constructor(private prisma: PrismaService) {}

  async enroll(userId: string, courseId: string) {
    const course = await this.prisma.course.findFirst({
      where: { id: courseId, published: true }
    });

    if (!course) throw new NotFoundException("Published course not found");

    const existing = await this.prisma.enrollment.findUnique({
      where: { userId_courseId: { userId, courseId } }
    });

    if (existing) throw new ConflictException("Already enrolled");

    return this.prisma.enrollment.create({
      data: {
        userId,
        courseId,
        status: "ACTIVE",
        course: { connect: { id: courseId } }
      }
    });
  }

  async myEnrollments(userId: string) {
    return this.prisma.enrollment.findMany({
      where: { userId },
      include: {
        course: {
          include: { category: true, lessons: true }
        },
        progress: true
      },
      orderBy: { startedAt: "desc" }
    });
  }
}
