import { IsString, IsOptional, IsEnum, IsArray, IsBoolean } from "class-validator";
import { CourseLevel } from "@prisma/client";

export class CreateCourseDto {
  @IsString()
  title: string;

  @IsString()
  description: string;

  @IsString()
  categoryId: string;

  @IsEnum(CourseLevel)
  level: CourseLevel;

  @IsOptional()
  @IsString()
  subtitle?: string;

  @IsOptional()
  @IsArray()
  @IsString({ each: true })
  tags?: string[];

  @IsOptional()
  @IsBoolean()
  published?: boolean;
}
